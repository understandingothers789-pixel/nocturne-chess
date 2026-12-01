"""Resource admission, including replacement of an existing large hash table."""

from dataclasses import asdict
import unittest
from unittest.mock import patch

from nocturne.engine.uci_types import parse_option
from nocturne.gui.engine_resources import format_hash_mb, validate_resource
from nocturne.gui.hardware import hash_budget_mb


class ResourceTests(unittest.TestCase):
    def test_hash_units_at_gigabyte_boundary_and_fractional_values(self):
        for amount, expected in ((512, "512 MB"), (1023, "1,023 MB"), (1024, "1 GB"),
                                 (1536, "1.5 GB"), (4096, "4 GB"), (1025, "1.001 GB")):
            with self.subTest(amount=amount):
                self.assertEqual(format_hash_mb(amount), expected)

    def test_custom_hash_uses_engine_bounds_and_memory_budget(self):
        option = parse_option("option name Hash type spin default 16 min 1 max 8192")
        profile = {"options": {"Hash": asdict(option)}, "values": {}}
        with patch("nocturne.gui.engine_resources.hash_budget_mb", return_value=1024):
            self.assertEqual(validate_resource(profile, "Hash", 768), 768)
            self.assertEqual(validate_resource(profile, "Hash", None), 16)
            for invalid in (0, 1025, 8193, "64\nquit"):
                with self.assertRaises(ValueError):
                    validate_resource(profile, "Hash", invalid)
        with self.assertRaises(ValueError):
            validate_resource(profile, "Threads", 2)

    def test_existing_hash_credit_still_reserves_system_memory(self):
        pages_per_mb = 1048576 // 4096
        values = {"SC_PAGE_SIZE": 4096, "SC_PHYS_PAGES": 32768 * pages_per_mb,
                  "SC_AVPHYS_PAGES": 6144 * pages_per_mb}
        with patch("nocturne.gui.hardware.os.name", "posix"), patch(
            "nocturne.gui.hardware.os.sysconf", side_effect=values.__getitem__, create=True
        ):
            self.assertEqual(hash_budget_mb(), 5120)
            self.assertEqual(hash_budget_mb(4096), 9216)
            self.assertEqual(hash_budget_mb(32768), 28672)


class AutomaticHashTests(unittest.TestCase):
    def test_pressure_and_recovery_include_replaceable_allocation(self):
        from nocturne.gui.hardware import automatic_hash_mb
        for budget, expected in ((4096, 2048), (5120, 2048), (16384, 2048), (2048, 2048)):
            with patch("nocturne.gui.hardware.hash_budget_mb", return_value=budget) as read:
                self.assertEqual(automatic_hash_mb(1024), expected)
                read.assert_called_once_with(1024)
        with patch("nocturne.gui.hardware.hash_budget_mb", return_value=None):
            self.assertEqual(automatic_hash_mb(), 256)

    def test_configured_ceiling_is_reached_after_memory_recovers(self):
        from nocturne.gui.hardware import automatic_hash_mb
        with patch("nocturne.gui.hardware.hash_budget_mb", return_value=4096):
            self.assertEqual(automatic_hash_mb(maximum=8192), 4096)
        with patch("nocturne.gui.hardware.hash_budget_mb", return_value=8192):
            self.assertEqual(automatic_hash_mb(maximum=8192), 8192)
        with patch("nocturne.gui.hardware.hash_budget_mb", return_value=7000):
            self.assertEqual(automatic_hash_mb(maximum=8192), 7000)
        with patch("nocturne.gui.hardware.hash_budget_mb", return_value=16384):
            self.assertEqual(automatic_hash_mb(1024, maximum=8192), 8192)
            self.assertEqual(automatic_hash_mb(1024, maximum=4320), 4320)
