import os
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import tempfile
import unittest
from dataclasses import asdict
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from zipfile import ZipFile

from PySide6.QtWidgets import QApplication, QInputDialog, QMessageBox, QPushButton
from nocturne.engine import stockfish_dev
from nocturne.engine.uci_types import parse_option
from nocturne.gui.engine_manager import EngineManager
from nocturne.gui.uci_connection import UciConnection


class EngineManagerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_download_buttons_select_distinct_release_channels(self):
        with patch("nocturne.gui.engine_manager.os", SimpleNamespace(name="nt")), \
                patch.object(EngineManager, "_download_stockfish") as download:
            dialog = EngineManager([], download_directory=Path.cwd())
            self.addCleanup(dialog.deleteLater)
            buttons = {button.text(): button for button in dialog.findChildren(QPushButton)}
            buttons["Download latest official build"].click()
            buttons["Download latest development build"].click()
        self.assertEqual([call.args[0] for call in download.call_args_list],
                         [stockfish_dev.install_official, stockfish_dev.install_development])

    def test_delete_lists_unprofiled_downloads_and_removes_only_the_confirmed_build(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "downloads"
            filename = "stockfish-windows-x86-64-universal.exe"
            selected = root / "sf_19" / "x86-64" / filename
            retained = root / ("a" * 40) / "x86-64" / filename
            external = Path(folder) / filename
            for path in (selected, retained, external):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"engine")
            profile = dict(id="selected", path=str(selected), name="Stockfish 19")
            dialog = EngineManager([profile], download_directory=root)
            self.addCleanup(dialog.deleteLater)
            deleted = []
            dialog.download_deleted.connect(deleted.append)

            def choose(_parent, _title, _label, items, **_options):
                self.assertEqual(len(items), 2)
                return next(item for item in items if "sf_19" in item), True

            with patch.object(QInputDialog, "getItem", side_effect=choose), patch.object(
                QMessageBox, "question", side_effect=[QMessageBox.StandardButton.Cancel, QMessageBox.StandardButton.Yes],
            ):
                dialog._delete_download()
                self.assertTrue(selected.exists())
                dialog._delete_download()
            self.assertFalse(selected.exists())
            self.assertTrue(retained.exists())
            self.assertTrue(external.exists())
            self.assertEqual(dialog.profiles, [])
            self.assertEqual(deleted, [str(selected)])

    def test_official_release_verifies_and_reuses_the_stable_asset(self):
        archive = BytesIO()
        filename = "stockfish-windows-x86-64-universal"
        with ZipFile(archive, "w") as output:
            output.writestr(f"stockfish/{filename}.exe", b"engine")
        payload = archive.getvalue()
        url = f"{stockfish_dev.REPOSITORY}/releases/download/sf_19/{filename}.zip"
        release = dict(tag_name="sf_19", draft=False, prerelease=False, assets=[
            dict(name=f"{filename}.zip", browser_download_url=url, size=len(payload),
                 digest=f"sha256:{sha256(payload).hexdigest()}")
        ])
        with tempfile.TemporaryDirectory() as folder, patch.object(
            stockfish_dev, "_open", side_effect=[
                BytesIO(json.dumps(release).encode()), BytesIO(payload), BytesIO(json.dumps(release).encode())
            ]
        ) as request:
            root = Path(folder)
            title, engine = stockfish_dev.install_official(root, "x86-64", lambda _: None)
            self.assertEqual(title, "Stockfish 19")
            self.assertEqual(engine.parent.parent.name, "sf_19")
            self.assertEqual(engine.read_bytes(), b"engine")
            self.assertEqual(stockfish_dev.install_official(root, "x86-64", lambda _: None), (title, engine))
            self.assertEqual([call.args[0] for call in request.call_args_list],
                             [f"{stockfish_dev.API}/releases/latest", url, f"{stockfish_dev.API}/releases/latest"])

    def test_select_detects_missing_options_and_preserves_profile_values(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(UciConnection, 'launch') as launch:
            path = Path(folder) / 'stockfish.exe'
            path.write_bytes(b'engine')
            option = parse_option('option name Debug Log File type string default <empty>')
            profiles = [dict(id='old', path=str(path), name='SF old', values={'Debug Log File': 'saved.log'},
                             options={option.name: asdict(option)}, options_detected=True,
                             options_signature=EngineManager._signature(path)),
                        dict(id='new', path=str(path), name='SF new', values={}, options={})]
            dialog = EngineManager(profiles, 'old')
            try:
                self.app.processEvents()
                launch.assert_not_called()
                self.assertEqual(dialog.widgets['Debug Log File'].text(), 'saved.log')
                dialog.selector.setCurrentIndex(1)
                self.app.processEvents()
                launch.assert_called_once_with(str(path))
                dialog.selector.setCurrentIndex(0)
                dialog._discovered(dict(path=str(path), name='Wrong profile', options={}))
                self.assertIn('Debug Log File', dialog.widgets)
                dialog.selector.setCurrentIndex(1)
                self.app.processEvents()
                dialog._discovered(dict(path=str(path), name='New Stockfish', options={option.name: option}))
                self.assertIn('Debug Log File', dialog.widgets)
                self.assertIn('1 advertised options', dialog.status.text())
                dialog.selector.setCurrentIndex(0)
                self.assertEqual(dialog.widgets['Debug Log File'].text(), 'saved.log')
            finally:
                dialog.reject()
                dialog.deleteLater()
                self.app.processEvents()

    def test_replaced_executable_is_redetected_and_failures_are_visible(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(UciConnection, 'launch') as launch:
            path = Path(folder) / 'sf.exe'
            path.write_bytes(b'old')
            signature = EngineManager._signature(path)
            path.write_bytes(b'new engine')
            dialog = EngineManager([dict(id='p', path=str(path), name='SF', values={}, options={},
                                         options_detected=True, options_signature=signature)], 'p')
            try:
                self.app.processEvents()
                launch.assert_called_once_with(str(path))
                dialog._failed('Engine blocked or failed to start')
                self.assertIn('blocked', dialog.status.text())
                dialog._detect()
                dialog._discovered(dict(path=str(path), name='SF', options={}))
                self.assertIn('no configurable options', dialog.status.text())
            finally:
                dialog.reject()
                dialog.deleteLater()
                self.app.processEvents()
