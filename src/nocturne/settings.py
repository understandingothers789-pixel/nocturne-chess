"""Validate persisted preferences before they cross into UI or search limits."""

import math
from .explorer import rating_groups, valid_explorer_month
from .maia import RATINGS as MAIA_RATINGS
from .pieces import DEFAULT_PIECE_SET, PIECE_SET_NAMES

BOARD_ARROW_PAIRS = {
    "stockfish-leela": ("Stockfish", "Leela"),
    "stockfish-maia": ("Stockfish", "Maia"),
    "leela-maia": ("Leela", "Maia"),
}
LICHESS_ARROW_LAYOUTS = ("lichess", "lichess-ranked", "lichess-evaluation")
BOARD_ARROW_LAYOUTS = ("classic", *LICHESS_ARROW_LAYOUTS, "nibbler", "nibbler-centipawns",
                       "nibbler-win-percentage", "nibbler-multipv", *BOARD_ARROW_PAIRS)

DEFAULTS = {
    "mode": "analysis",
    "engine_cpu_budget": 100,
    "maia_move_limit": 5,
    "maia_rating_min": 600,
    "maia_rating_max": 3000,
    "bottom_moves_collapsed": False,
    "reserve_five_candidate_rows": False,
    "human_color": 1,
    "difficulty": "Intermediate",
    "seconds": 0,
    "increment": 0,
    "takebacks": True,
    "white_name": "White",
    "black_name": "Black",
    "white_engine": "external",
    "black_engine": "external",
    "theme": "Classic",
    "piece_set": DEFAULT_PIECE_SET,
    "piece_set_version": 2,
    "appearance_version": 1,
    "light": False,
    "coordinates": True,
    "show_clocks": True,
    "detailed_clocks": False,
    "maia_enabled": True,
    "leela_enabled": False,
    "exclusive_analysis_models": False,
    "leela_side": "black",
    "leela_rating": 2700,
    "leela_gap": 250,
    "leela_seconds": 20,
    "leela_limit": "time",
    "leela_nodes": 100000,
    "leela_batch_size": 8,
    "analysis_time_enabled": True,
    "analysis_nodes_enabled": True,
    "leela_gpu_auto": True,
    "leela_nps_limit": 256,
    "leela_workload": "normal",
    "leela_on_demand": False,
    "leela_follow_board": True,
    "leela_device": 0,
    "maia_rating": 1800,
    "maia_device": "auto",
    "show_maia_insights": True,
    "swap_rating_game_line": False,
    "maia_arrows": True,
    "maia_arrow_count": 3,
    "maia_blend_weight": 50,
    "show_raw_pgn": False,
    "raw_pgn_version": 1,
    "expand_pv": False,
    "expand_pv_version": 2,
    "cursor_preview": True,
    "cursor_preview_version": 1,
    "wheel_game_moves": True,
    "wheel_analysis_moves": True,
    "animations": False,
    "animation_version": 1,
    "overlays": True,
    "show_eval_graph": True,
    "hash_mb": 32,
    "analysis_depth": 128,
    "analysis_seconds": 600.0,
    "review_seconds": 3.0,
    "review_confirm": True,
    "analysis_snapshots": False,
    "checkpoint_history": False,
    "checkpoint_background": False,
    "checkpoint_precise": False,
    "tactic_min_ply": 4,
    "tactic_max_ply": 12,
    "details": False,
    "pv_font_increase": 20,
    "show_seldepth": False,
    "show_game_line_notes": True,
    "show_maia_eval_label": True,
    "show_maia_eval_bar": True,
    "smart_move": True,
    "candidate_style": "lines",
    "board_arrow_layout": "classic",
    "candidate_loss_arrows": False,
    "candidate_arrow_green_cp": 20,
    "candidate_arrow_yellow_cp": 50,
    "candidate_marker_version": 1,
    "branch_arrows": True,
    "layout": "classic",
    "analysis_kind": "nodes",
    "multipv": 1,
    "analysis_menu_version": 1,
    "explorer_enabled": False,
    "explorer_enabled_version": 1,
    "explorer_statistics": False,
    "explorer_source": "chessdb",
    "explorer_source_user_set": False,
    "explorer_speed": "all",
    "explorer_rating": 0,
    "explorer_rating_groups": (),
    "explorer_since": "",
    "explorer_until": "",
    "engine_id": "",
    "analysis_nodes": 1_000_000_000,
    "analysis_limit_version": 2,
    "auto_eval_nodes": 200_000_000,
    "auto_eval_limit_version": 2,
    "auto_play_depth": 50,
    "auto_play_multipv": 3,
    "auto_play_nodes": 10_000_000,
    "reanalyze_on_navigation": False,
    "external_path": "",
    "syzygy_path": "",
    "watch_delay_ms": 500,
}


def normalize(data) -> dict:
    data = data if isinstance(data, dict) else {}
    result = DEFAULTS.copy()
    choices = {
        "mode": ("human_ai", "human", "ai_ai", "analysis"),
        "human_color": (-1, 0, 1),
        "maia_rating": MAIA_RATINGS,
        "maia_device": ("auto", "cpu"),
        "maia_arrow_count": (1, 3, 5),
        "difficulty": ("Beginner", "Casual", "Intermediate", "Advanced", "Expert", "Maximum"),
        "layout": ("classic", "analysis-left"),
        "analysis_kind": ("infinite", "explore", "bounded", "nodes"),
        "candidate_style": ("arrows", "lines"),
        "board_arrow_layout": BOARD_ARROW_LAYOUTS,
        "explorer_source": ("masters", "lichess", "chessdb"),
        "explorer_speed": ("all", "ultraBullet", "bullet", "blitz", "rapid", "classical", "correspondence"),
        "explorer_rating": (0, 1000, 1200, 1400, 1600, 1800, 2000, 2200, 2500),
        "theme": ("Classic", "Grey", "Walnut", "Slate", "Forest", "Midnight"),
        "piece_set": PIECE_SET_NAMES,
        "white_engine": ("custom", "external"),
        "black_engine": ("custom", "external"),
    }
    for key, options in choices.items():
        if key == "explorer_rating" and type(data.get(key)) is not int:
            continue
        if data.get(key) in options:
            result[key] = data[key]
    since, until = data.get("explorer_since", ""), data.get("explorer_until", "")
    if valid_explorer_month(since) and valid_explorer_month(until) and (not since or not until or since <= until):
        result.update(explorer_since=since, explorer_until=until)
    try:
        result["explorer_rating_groups"] = rating_groups(data.get("explorer_rating_groups", ()))
    except ValueError:
        pass
    # Upgrade the old default once; later explicit palette choices are retained.
    if data.get("appearance_version") != 1 and data.get("theme", "Forest") == "Forest":
        result["theme"] = "Classic"
    # Preserve existing Cburnett selections under the new Lichess name. The
    # retired Original style falls back to the default Nibbler pieces.
    if data.get("piece_set") == "Cburnett":
        result["piece_set"] = "Lichess"
    elif data.get("piece_set") == "Original":
        result["piece_set"] = DEFAULT_PIECE_SET
    elif data.get("piece_set_version") != 2:
        result["piece_set"] = DEFAULT_PIECE_SET
    result["piece_set_version"] = 2
    if data.get("candidate_marker_version") != 1:
        result["candidate_style"] = "lines"
    # A saved source from the older UI remains selected even if its panel was
    # hidden. New installs stay offline; the new explicit opt-out is respected.
    if "explorer_statistics" not in data:
        result["explorer_statistics"] = (data.get("explorer_enabled") is True
                                         or data.get("explorer_source") in choices["explorer_source"])
    for key in (
        "light",
        "coordinates",
        "show_clocks",
        "detailed_clocks",
        "show_raw_pgn",
        "maia_enabled",
        "leela_enabled",
        "leela_on_demand",
        "exclusive_analysis_models",
        "analysis_time_enabled",
        "analysis_nodes_enabled",
        "leela_gpu_auto",
        "leela_follow_board",
        "maia_arrows",
        "show_maia_insights",
        "swap_rating_game_line",
        "bottom_moves_collapsed",
        "reserve_five_candidate_rows",
        "expand_pv",
        "cursor_preview",
        "wheel_game_moves",
        "wheel_analysis_moves",
        "animations",
        "overlays",
        "show_eval_graph",
        "takebacks",
        "smart_move",
        "branch_arrows",
        "candidate_loss_arrows",
        "details",
        "show_seldepth",
        "show_game_line_notes",
        "show_maia_eval_label",
        "show_maia_eval_bar",
        "explorer_enabled",
        "explorer_statistics",
        "reanalyze_on_navigation",
        "review_confirm",
        "analysis_snapshots",
        "checkpoint_history",
        "checkpoint_background",
        "checkpoint_precise",
    ):
        if isinstance(data.get(key), bool):
            result[key] = data[key]
    # Prefer instant placement, including profiles saved with the old default.
    if data.get("animation_version") != 1:
        result["animations"] = False
    # The database explorer used to be enabled in some saved profiles. Make
    # the new opt-in default consistent on the first run after this change.
    if data.get("explorer_enabled_version") != 1:
        result["explorer_enabled"] = False
    if data.get("raw_pgn_version") != 1:
        result["show_raw_pgn"] = False
    # Older builds could preserve the global expand-all setting. Reset it once
    # to the compact default, then respect later explicit user choices.
    if data.get("expand_pv_version") != 2:
        result["expand_pv"] = False
    # Adopt the cursor board once for older profiles, then preserve opt-outs.
    if data.get("cursor_preview_version") != 1:
        result["cursor_preview"] = True
    for key, minimum, maximum in (
        ("maia_blend_weight", 0, 100),
        ("hash_mb", 1, 65536),
        ("analysis_depth", 1, 128),
        ("multipv", 1, 32),
        ("analysis_nodes", 0, 2_000_000_000),
        ("auto_eval_nodes", 0, 2_000_000_000),
        ("auto_play_depth", 1, 128),
        ("auto_play_multipv", 1, 32),
        ("auto_play_nodes", 1, 2_000_000_000),
        ("analysis_seconds", 0.05, 600),
        ("review_seconds", 0.05, 600),
        ("seconds", 0, 86400),
        ("increment", 0, 600),
        ("watch_delay_ms", 0, 3000),
    ):
        value = data.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value):
            value = min(maximum, max(minimum, value))
            result[key] = float(value) if key in ("analysis_seconds", "review_seconds") else int(value)
    # Give existing installs the new useful node-based defaults once.
    if data.get("analysis_limit_version") not in (1, 2):
        if data.get("analysis_kind") == "infinite":
            result["analysis_kind"] = "bounded"
        if data.get("analysis_nodes", 0) == 0:
            result["analysis_nodes"] = 1_000_000_000
        if data.get("analysis_depth", 24) == 24:
            result["analysis_depth"] = 128
        if data.get("analysis_seconds", 3.0) == 3.0:
            result["analysis_seconds"] = 600.0
    # The old default also imposed a hidden ten-minute/depth limit. Use a
    # true node-only search for that default; keep explicitly customized limits.
    if (data.get("analysis_limit_version") != 2 and result["analysis_kind"] == "bounded"
            and result["analysis_depth"] == 128 and result["analysis_seconds"] == 600
            and result["analysis_nodes"]):
        result["analysis_kind"] = "nodes"
    if result["analysis_kind"] == "nodes" and not result["analysis_nodes"]:
        result["analysis_kind"] = "infinite"
    # Earlier builds shipped the auto-evaluation menu with 10M (and a short
    # lived 20M default). Upgrade those defaults to the requested 200M once.
    if data.get("auto_eval_limit_version") != 2 and data.get("auto_eval_nodes") in (10_000_000, 20_000_000):
        result["auto_eval_nodes"] = 200_000_000
    for key, limit in (
        ("engine_id", 128),
        ("white_name", 80),
        ("black_name", 80),
        ("external_path", 4096),
        ("syzygy_path", 4096),
    ):
        if isinstance(data.get(key), str):
            result[key] = data[key].strip()[:limit]
    # Older Live/Bounded modes always searched one PV despite the stored spin value.
    if data.get("analysis_menu_version") != 1 and data.get("analysis_kind") in ("infinite", "bounded"):
        result["multipv"] = 1
    result["analysis_limit_version"] = 2
    result["auto_eval_limit_version"] = 2
    budget = data.get("engine_cpu_budget", 100)
    result["engine_cpu_budget"] = budget if type(budget) is int and 1 <= budget <= 100 else 100
    limit = data.get("maia_move_limit", 5)
    result["maia_move_limit"] = limit if type(limit) is int and 1 <= limit <= 64 else 5
    low, high = data.get("maia_rating_min", 600), data.get("maia_rating_max", 3000)
    if type(low) is int and type(high) is int and low in MAIA_RATINGS and high in MAIA_RATINGS and low < high:
        result["maia_rating_min"], result["maia_rating_max"] = low, high
    result["maia_rating"] = max(result["maia_rating_min"], min(result["maia_rating_max"], result["maia_rating"]))
    increase = data.get("pv_font_increase", 20)
    result["pv_font_increase"] = increase if type(increase) is int and 0 <= increase <= 100 else 20
    for key, default in (("candidate_arrow_green_cp", 20), ("candidate_arrow_yellow_cp", 50)):
        value = data.get(key)
        result[key] = value if type(value) is int and 1 <= value <= 2000 else default
    if result["candidate_arrow_yellow_cp"] < result["candidate_arrow_green_cp"]:
        result["candidate_arrow_yellow_cp"] = result["candidate_arrow_green_cp"]
    result["leela_workload"] = data.get("leela_workload") if data.get("leela_workload") in ("normal", "low", "minimal") else "normal"
    result['leela_limit'] = data.get('leela_limit') if data.get('leela_limit') in ('time', 'nodes', 'both', 'infinite') else 'time'
    result['tactic_min_ply'] = max(1, min(64, int(data.get('tactic_min_ply', 4)))) if type(data.get('tactic_min_ply', 4)) is int else 4
    result['tactic_max_ply'] = max(result['tactic_min_ply'], min(128, data.get('tactic_max_ply', 12))) if type(data.get('tactic_max_ply', 12)) is int else max(result['tactic_min_ply'], 12)
    result['leela_side'] = 'white' if data.get('leela_side') == 'white' else 'black'
    for key, low, high in (('leela_nps_limit', 0, 1000000), ('leela_rating', 800, 3500), ('leela_gap', -2000, 2000),
                           ('leela_seconds', 1, 120), ('leela_device', 0, 31), ('leela_nodes', 1, 2000000000), ('leela_batch_size', 1, 512)):
        value = data.get(key)
        if type(value) is int:
            result[key] = max(low, min(high, value))
    if result['leela_enabled'] and result['exclusive_analysis_models']:
        result['maia_enabled'] = False
    return result
