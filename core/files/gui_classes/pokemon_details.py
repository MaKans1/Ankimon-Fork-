import math
from math import exp
import json
from typing import Any
import re

from aqt import mw, qconnect
from aqt.utils import showWarning
from PyQt6.QtGui import QPixmap, QPainter, QIcon, QColor, QPolygonF, QPen, QBrush
from PyQt6.QtCore import Qt, QPointF, QRectF
from PyQt6.QtWidgets import QScrollArea
from PyQt6.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QWidget,
    QMessageBox,
    QTabWidget,
    QGridLayout,
    QSizePolicy,
)

from ..business import (
    calculate_pokemon_go_cp,
    pokemon_go_raw_stats,
    calculate_cpm,
    cp_breakdown_tooltip,
)
from ..pyobj.attack_dialog import AttackDialog
from ..pyobj.pokemon_trade import PokemonTrade
from ..pyobj.error_handler import show_warning_with_traceback
from ..pyobj.pokemon_obj import PokemonObject
from ..pyobj.InfoLogger import ShowInfoLogger
from ..functions.pokedex_functions import (
    get_pokemon_diff_lang_name,
    get_pokemon_descriptions,
    get_all_pokemon_moves,
    find_details_move,
    search_pokedex_by_id,
)
from ..functions.pokemon_functions import find_experience_for_level
from ..functions.friendship_evolution import evolution_readiness
from ..functions.gui_functions import type_icon_path, move_category_path
from ..functions.sprite_functions import get_sprite_path
from ..gui_entities import MovieSplashLabel
from ..business import split_string_by_length
from ..utils import format_move_name, load_custom_font
from ..resources import (
    icon_path,
    addon_dir,
    mainpokemon_path,
    mypokemon_path,
    pokemon_history_path,
    pokemon_tm_learnset_path,
    itembag_path,
)
from ..texts import (
    attack_details_window_template,
    attack_details_window_template_end,
    remember_attack_details_window_template,
    remember_attack_details_window_template_end,
)


def _lookup_move_data(attack: str):
    """Find move data using raw/normalized keys, without localized names."""
    move = find_details_move(attack)
    if move:
        return move
    normalized = re.sub(r"[^a-z0-9]", "", attack.lower())
    move = find_details_move(normalized)
    if move:
        return move
    return find_details_move("tackle")


def _evo_cycler(pages, live_widget, live_id, font):
    """<- pink box -> (user 2026-11-04): one page per evolution, A-Z, each with its
    requirement; the arrows wrap round. The evolution the box was already about keeps
    that widget (live friendship text or the Evolve now button) and opens first."""
    from PyQt6.QtWidgets import QStackedWidget, QToolButton, QWidget, QHBoxLayout, QLabel
    if live_widget is not None and not any(live_id is not None and int(p["id"]) == int(live_id) for p in pages):
        return live_widget                      # can't place it: leave the box as it was
    stack = QStackedWidget()
    stack.setFixedWidth(230)
    start = 0
    for i, p in enumerate(pages):
        if live_widget is not None and int(p["id"]) == int(live_id):
            w, start = live_widget, i
        else:
            w = QLabel(str(p["text"]).replace("\u00e9", "e").replace("\u00c9", "E"))
            w.setFont(font)
            w.setWordWrap(True)
            w.setFixedWidth(230)
            w.setAlignment(Qt.AlignmentFlag.AlignCenter)
            w.setStyleSheet("color: #FF69B4;")
        stack.addWidget(w)
    stack.setCurrentIndex(start)
    n = len(pages)

    def arrow(text, step, tip):
        b = QToolButton()
        b.setText(text)
        b.setAutoRaise(True)
        b.setToolTip(tip)
        b.setCursor(Qt.CursorShape.PointingHandCursor)
        b.setStyleSheet("QToolButton { color: #FF69B4; border: none; font-size: 16px; padding: 0 2px; }"
                        " QToolButton:hover { color: #FF8DC7; }")
        b.clicked.connect(lambda _=False: stack.setCurrentIndex((stack.currentIndex() + step) % n))
        return b

    box = QWidget()
    lay = QHBoxLayout(box)
    lay.setContentsMargins(0, 0, 0, 0)
    lay.setSpacing(2)
    lay.addStretch(1)
    lay.addWidget(arrow("\u25c0", -1, "Previous evolution (A-Z)"), 0, Qt.AlignmentFlag.AlignVCenter)
    lay.addWidget(stack)
    lay.addWidget(arrow("\u25b6", 1, "Next evolution (A-Z)"), 0, Qt.AlignmentFlag.AlignVCenter)
    lay.addStretch(1)
    return box


def PokemonCollectionDetails(
    name: str,
    level: int,
    id: int,
    shiny: bool,
    ability: str,
    type: list[str],
    detail_stats: dict[Any, Any],
    attacks: list[str],
    base_experience: int,
    growth_rate,
    ev: dict[str, int],
    iv: dict[str, int],
    gender: str,
    nickname: str,
    individual_id: str,
    pokemon_defeated: int,
    everstone: bool,
    captured_date: str,
    language: int,
    gif_in_collection,
    remove_levelcap: bool,
    logger: ShowInfoLogger,
    refresh_callback,
    initial_tab_index: int = 0,
    tab_changed_callback=None,
    nature: str = "serious",
    base_stats: dict = None,
    friendship: int = 0,
    evolution_rejected: bool = False,
    friendship_time_enabled: bool = True,
):
    # Create a layout for the details panel
    try:
        readiness = evolution_readiness(
            {
                "id": id,
                "friendship": friendship,
                "everstone": everstone,
                "evolution_rejected": evolution_rejected,
                "level": level,
                "attacks": attacks,
            }
        )
        lang_name = _cap1(get_pokemon_diff_lang_name(int(id), language))
        # Ankimon 2.6: an Unown's letter - in its name and sprite (functions/unown.py)
        try:
            from ..functions.unown import form_by_iid, letter as _unown_letter
            _unown_form = form_by_iid(individual_id)
        except Exception:
            _unown_form = None
        if _unown_form:
            lang_name = "%s %s" % (lang_name, _unown_letter(_unown_form))
        lang_desc = get_pokemon_descriptions(int(id), language)
        description = lang_desc
        layout = QVBoxLayout()
        typelayout = QHBoxLayout()
        attackslayout = QVBoxLayout()
        # Display the Pokémon image
        pkmnimage_label = QLabel()
        pkmnpixmap = QPixmap()
        pkmnimage_path = get_sprite_path(
            "front", "gif" if gif_in_collection else "png", id, shiny, gender, form=_unown_form
        )
        try:        # today's Mega looks like one in its details too (user 2026-11-21)
            from ..functions import mega as _mega
            pkmnimage_path = _mega.look(individual_id, id, shiny, gender, "front",
                                        "gif" if gif_in_collection else "png") or pkmnimage_path
        except Exception:
            pass

        if gif_in_collection:
            pkmnimage_label = MovieSplashLabel(pkmnimage_path)
        else:
            if not pkmnpixmap.load(str(pkmnimage_path)):
                logger.log_and_showinfo(
                    "warning", f"Failed to load Pokémon image: {pkmnimage_path}"
                )
            max_width = 150
            original_width = pkmnpixmap.width()
            original_height = pkmnpixmap.height()
            new_width = max_width
            new_height = (original_height * max_width) // original_width
            pkmnpixmap = pkmnpixmap.scaled(new_width, new_height)
            pkmnimage_label.setPixmap(pkmnpixmap)

        # Load and set type icons
        typeimage_file = f"{type[0].lower()}.png"
        typeimage_path = addon_dir / "addon_sprites" / "Types" / typeimage_file
        pkmntype_label = QLabel()
        pkmntypepixmap = QPixmap()
        if pkmntypepixmap.load(str(typeimage_path)):
            # Optional: Scale type icon to a fixed size (e.g., 50x50) to fit nicely
            pkmntypepixmap = pkmntypepixmap.scaled(
                50, 50, Qt.AspectRatioMode.KeepAspectRatio
            )
            pkmntype_label.setPixmap(pkmntypepixmap)
        else:
            logger.log_and_showinfo(
                "warning", f"Failed to load type icon: {typeimage_path}"
            )

        if len(type) > 1:
            type_image_file2 = f"{type[1].lower()}.png"
            typeimage_path2 = addon_dir / "addon_sprites" / "Types" / type_image_file2
            pkmntype_label2 = QLabel()
            pkmntypepixmap2 = QPixmap()
            if pkmntypepixmap2.load(str(typeimage_path2)):
                # Optional: Scale second type icon similarly
                pkmntypepixmap2 = pkmntypepixmap2.scaled(
                    50, 50, Qt.AspectRatioMode.KeepAspectRatio
                )
                pkmntype_label2.setPixmap(pkmntypepixmap2)
            else:
                logger.log_and_showinfo(
                    "warning", f"Failed to load type icon: {typeimage_path2}"
                )

        # Custom font
        custom_font = load_custom_font(20, language)
        namefont = load_custom_font(30, language)
        namefont.setUnderline(True)

        if nickname is None:
            capitalized_name = f"{_cap1(lang_name)} {' ⭐ ' if shiny else ''}"
        else:
            capitalized_name = (
                f"{nickname} {' ⭐ ' if shiny else ''} ({_cap1(lang_name)})"
            )
        if (
            language == 11
            or language == 12
            or language == 4
            or language == 3
            or language == 2
            or language == 1
        ):
            result = list(split_string_by_length(description, 30))
        else:
            result = list(split_string_by_length(description, 55))
        description_formated = "\n".join(result)
        description_txt = f"Description: \n {description_formated}"
        lvl = f" Level: {level}"
        ability_txt = f" Ability: {ability.capitalize()}"
        type_txt = f" Type:"
        stats_list = []
        for key, val in detail_stats.items():
            if key not in ("hp", "atk", "def", "spa", "spd", "spe"):
                continue
            stat = PokemonObject.calc_stat(key, val, level, iv[key], ev[key], nature)
            stats_list.append(stat)
        stats_list.append(detail_stats.get("xp", 0))
        stats_txt = f"Stats:\n Hp: {stats_list[0]}\n Attack: {stats_list[1]}\n Defense: {stats_list[2]}\n Special-attack: {stats_list[3]}\n Special-defense: {stats_list[4]}\n Speed: {stats_list[5]}\n XP: {stats_list[6]}"
        attacks_txt = "MOVES:"
        for attack in attacks:
            attacks_txt += f"\n{attack.capitalize()}"

        _stats_dict = {
            "hp": stats_list[0],
            "atk": stats_list[1],
            "def": stats_list[2],
            "spa": stats_list[3],
            "spd": stats_list[4],
            "spe": stats_list[5],
            "xp": stats_list[6],
            "friendship": friendship,
        }
        # Ankimon 2.5: training points - the "+" next to a stat raises its IV
        _training = None
        try:
            from ..functions import training as _trn
            _trec = mw.ankimon_db.get_pokemon(individual_id) or {}

            def _train(stat):
                msg = _trn.train(individual_id, stat)
                if msg:
                    logger.log_and_showinfo("info", msg)
                try:
                    from ..singletons import pokemon_pc
                    if pokemon_pc.isVisible():
                        pokemon_pc.show_pokemon_details({"individual_id": individual_id})
                except Exception:
                    pass
            _training = {"points": _trn.available(_trec), "iv": dict(_trec.get("iv") or iv or {}),
                         "per": _trn.step(), "max": _trn.IV_MAX, "train": _train}
        except Exception:
            _training = None
        CompleteTable_layout = PokemonDetailsStats(
            _stats_dict,
            growth_rate,
            level,
            remove_levelcap,
            language,
            friendship_bar_max=readiness["bar_max"],
            training=_training,
        )

        if gender == "M":
            gender_symbol = "♂"
        elif gender == "F":
            gender_symbol = "♀"
        elif gender == "N":
            gender_symbol = ""
        else:
            gender_symbol = ""

        _cp_stats = base_stats if base_stats is not None else detail_stats
        _attack, _defense, _stamina = pokemon_go_raw_stats(_cp_stats, iv, ev)
        cp_value = calculate_pokemon_go_cp(_attack, _defense, _stamina, level)
        cp_txt = f"CP {cp_value:,}"
        cp_tooltip = cp_breakdown_tooltip(
            {"base_stats": _cp_stats, "iv": iv, "ev": ev, "level": level}
        )

        name_label = QLabel(f"{capitalized_name} - {gender_symbol}")
        name_label.setFont(namefont)
        description_label = QLabel(description_txt)
        level_label = QLabel(lvl)
        cp_label = QLabel(cp_txt)
        cp_label.setToolTip(cp_tooltip)
        ability_label = QLabel(ability_txt)
        try:                                   # Ankimon 2.5: hover for what the ability does
            from ..functions.details_info import ability_desc
            _ad = ability_desc(ability)
            if _ad:
                ability_label.setToolTip(_ad)
                ability_label.setCursor(Qt.CursorShape.WhatsThisCursor)
        except Exception:
            pass
        attacks_label = QLabel(attacks_txt)
        pokemon_defeated_label = QLabel(f"Pokémon Defeated: {pokemon_defeated}")
        if captured_date is not None:
            captured_date_label = QLabel(f"Captured: {captured_date.split()[0]}")
        else:
            captured_date_label = QLabel(f"Captured: N/A")
        # The pixel fonts draw a capital E-acute like a small e ("POKeMON"):
        # these all-caps labels get a plain E.
        for _lbl in (name_label, description_label, level_label, cp_label, ability_label,
                     attacks_label, pokemon_defeated_label, captured_date_label):
            _lbl.setText(_lbl.text().replace("\u00e9", "e").replace("\u00c9", "E"))
        # Friendship-evolution UI: an actionable "Evolve now" button when the
        # Pokémon is ready, otherwise the requirement line (e.g. "40 friendship
        # to evolve into Espeon · needs Day"). Only shown when relevant.
        evolution_req_widget = None
        # A secondary note shown alongside the Evolve button when the user
        # previously rejected this evolution (soft state) — the manual button
        # stays available so they can still evolve on demand.
        evolution_note_widget = None
        # The friendship/time evolution feature is gated behind a master toggle,
        # so its UI must only appear when the toggle is on. Plain LEVEL-method
        # evolution UI is base-game behaviour and always shows.
        show_evolution_ui = readiness["method"] == "level" or (
            readiness["method"] == "friendship" and friendship_time_enabled
        )
        if show_evolution_ui and readiness["ready"]:
            evo_name = readiness["evo_name"] or "the next form"
            evolve_now_button = QPushButton(f"✨ Evolve into {evo_name} now")
            evolve_now_button.setFont(custom_font)
            evolve_now_button.setFixedWidth(230)
            evolve_now_button.setStyleSheet(
                "QPushButton { background-color: #FF69B4; color: white;"
                " border-radius: 6px; padding: 5px; font-weight: bold; }"
                " QPushButton:hover { background-color: #FF8DC7; }"
            )

            def evolve_now():
                # Lazy import: evo_window is a singleton built after this module
                # is first imported, so importing it at module top would cycle.
                from ..singletons import evo_window

                # ask_pokemon_evo is modeless and returns immediately, so a
                # refresh here would run BEFORE the user confirms — a no-op. The
                # real refresh happens inside evolve_pokemon after confirmation.
                evo_window.ask_pokemon_evo(individual_id, id, readiness["evo_id"])

            qconnect(evolve_now_button.clicked, evolve_now)
            evolution_req_widget = evolve_now_button

            if readiness.get("rejected"):
                evolution_note_label = QLabel(
                    "Evolution rejected — tap Evolve now to override"
                )
                evolution_note_label.setFont(custom_font)
                evolution_note_label.setWordWrap(True)
                evolution_note_label.setFixedWidth(230)
                evolution_note_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                evolution_note_label.setStyleSheet("color: #FF69B4;")
                evolution_note_widget = evolution_note_label
        elif show_evolution_ui and readiness["status_text"]:
            evolution_req_label = QLabel(readiness["status_text"])
            evolution_req_label.setFont(custom_font)
            evolution_req_label.setWordWrap(True)
            evolution_req_label.setFixedWidth(230)
            evolution_req_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            evolution_req_label.setStyleSheet("color: #FF69B4;")
            evolution_req_widget = evolution_req_label
        else:
            # Ankimon 2.5: always say what it takes to evolve (a level, a stone,
            # the no-trade rule...) where "Evolve now" would appear
            try:
                from ..functions.details_info import evolution_hint
                _hint = evolution_hint(id, level, everstone)
            except Exception:
                _hint = ""
            if _hint:
                evolution_req_label = QLabel(_hint.replace("\u00e9", "e").replace("\u00c9", "E"))
                evolution_req_label.setFont(custom_font)
                evolution_req_label.setWordWrap(True)
                evolution_req_label.setFixedWidth(230)
                evolution_req_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
                evolution_req_label.setStyleSheet(
                    "color: gray;" if _hint == "Fully evolved" else "color: #FF69B4;")
                evolution_req_widget = evolution_req_label

        level_label.setFont(custom_font)
        cp_label.setFont(custom_font)
        type_label = QLabel("Type:")
        type_label.setFont(custom_font)
        ability_label.setFont(custom_font)
        attacks_label.setFont(custom_font)
        description_label.setFont(
            load_custom_font(15 if language != 1 else 20, language)
        )
        pokemon_defeated_label.setFont(custom_font)
        captured_date_label.setFont(custom_font)

        if gif_in_collection is False:
            pkmnimage_label.setFixedHeight(100)
        pkmnimage_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        level_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        type_label.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignCenter
        )
        ability_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        attacks_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pokemon_defeated_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        captured_date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        level_label.setFixedWidth(230)
        ability_label.setFixedWidth(230)
        attacks_label.setFixedWidth(230)
        attacks_label.setFixedHeight(70)

        first_layout = QHBoxLayout()
        TopL_layout_Box = QVBoxLayout()
        TopR_layout_Box = QVBoxLayout()
        typelayout_widget = QWidget()
        TopL_layout_Box.addWidget(level_label)
        TopL_layout_Box.addWidget(cp_label)
        TopL_layout_Box.addWidget(pkmnimage_label)

        typelayout.addWidget(type_label)
        typelayout.addWidget(pkmntype_label)
        pkmntype_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        if len(type) > 1:
            typelayout.addWidget(pkmntype_label2)
            pkmntype_label2.setAlignment(
                Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignBottom
            )

        typelayout_widget.setLayout(typelayout)
        typelayout_widget.setFixedWidth(230)
        TopL_layout_Box.addWidget(typelayout_widget)
        TopL_layout_Box.addWidget(ability_label)
        TopL_layout_Box.addWidget(captured_date_label)
        TopL_layout_Box.addWidget(pokemon_defeated_label)
        # Several evolutions (Eevee...): arrows either side of the pink box page through each
        # one's requirement, A-Z (user 2026-11-04)
        if not everstone:
            try:
                from ..functions.details_info import evolution_pages
                _pages = evolution_pages(id, level, friendship, friendship_time_enabled, attacks)
            except Exception:
                _pages = []
            if len(_pages) > 1:
                _live = show_evolution_ui and (readiness["ready"] or bool(readiness["status_text"]))
                evolution_req_widget = _evo_cycler(_pages, evolution_req_widget if _live else None,
                                                   readiness.get("evo_id"), custom_font)
        if evolution_req_widget is not None:
            TopL_layout_Box.addWidget(evolution_req_widget)
        if evolution_note_widget is not None:
            TopL_layout_Box.addWidget(evolution_note_widget)

        # Ankimon 2.5: the move buttons use the moves as they are NOW, and the
        # panel redraws after a change (it kept showing the moves it opened with)
        def _live_attacks():
            try:
                return list((mw.ankimon_db.get_pokemon(individual_id) or {}).get("attacks") or attacks)
            except Exception:
                return list(attacks)

        def _redraw_details():
            try:
                from ..singletons import pokemon_pc
                if pokemon_pc.isVisible():
                    pokemon_pc.show_pokemon_details({"individual_id": individual_id})
            except Exception:
                pass

        def _then_redraw(fn):
            def run():
                fn()
                _redraw_details()
            return run

        attacks_details_button = QPushButton("Attack Details")
        qconnect(attacks_details_button.clicked, lambda: attack_details_window(_live_attacks()))
        remember_attacks_details_button = QPushButton("Remember Attacks")
        all_attacks = get_all_pokemon_moves(name, level)
        qconnect(
            remember_attacks_details_button.clicked,
            _then_redraw(lambda: remember_attack_details_window(
                individual_id, _live_attacks(), all_attacks, logger)),
        )
        forget_attacks_details_button = QPushButton("Forget Attacks")
        qconnect(
            forget_attacks_details_button.clicked,
            _then_redraw(lambda: forget_attack_details_window(individual_id, _live_attacks(), logger)),
        )

        tm_attacks_details_button = QPushButton("Learn attacks from TMs")
        qconnect(
            tm_attacks_details_button.clicked,
            _then_redraw(lambda: tm_attack_details_window(id, individual_id, _live_attacks(), logger)),
        )

        TopR_layout_Box.addWidget(attacks_label)
        TopR_layout_Box.addWidget(attacks_details_button)
        TopR_layout_Box.addWidget(remember_attacks_details_button)
        TopR_layout_Box.addWidget(forget_attacks_details_button)
        TopR_layout_Box.addWidget(tm_attacks_details_button)

        first_layout.addLayout(TopL_layout_Box)
        first_layout.addLayout(TopR_layout_Box)

        layout.addWidget(name_label)
        layout.addLayout(first_layout)
        layout.addWidget(description_label)

        # Create tabbed widget for Stats / IV / EV
        stats_tabs = QTabWidget()

        # Tab 1: Stats
        stats_widget = QWidget()
        stats_widget.setLayout(CompleteTable_layout)
        stats_tabs.addTab(stats_widget, "Stats")

        # Tab 2: IV
        iv_widget = QWidget()
        iv_layout = create_iv_ev_tab_layout(iv, "IV", 31, language)
        iv_widget.setLayout(iv_layout)
        stats_tabs.addTab(iv_widget, "IV")

        # Tab 3: EV
        ev_widget = QWidget()
        ev_layout = create_iv_ev_tab_layout(ev, "EV", 255, language)
        ev_widget.setLayout(ev_layout)
        stats_tabs.addTab(ev_widget, "EV")

        stats_tabs.setFixedHeight(220)

        # Set initial tab and connect callback for persistence
        stats_tabs.setCurrentIndex(initial_tab_index)
        if tab_changed_callback:
            stats_tabs.currentChanged.connect(tab_changed_callback)

        layout.addWidget(stats_tabs)

        free_pokemon_button = QPushButton("Release Pokémon")
        qconnect(
            free_pokemon_button.clicked,
            lambda: PokemonFree(individual_id, name, logger, refresh_callback),
        )
        trade_pokemon_button = QPushButton("Trade Pokémon")
        qconnect(
            trade_pokemon_button.clicked,
            lambda: PokemonTrade(
                name,
                id,
                level,
                ability,
                iv,
                ev,
                gender,
                attacks,
                individual_id,
                shiny,
                logger,
                refresh_callback,
            ),
        )
        rename_button = QPushButton("Rename Pokémon")
        rename_input = QLineEdit()
        rename_input.setPlaceholderText("Enter a new Nickname for your Pokémon")
        qconnect(
            rename_button.clicked,
            lambda: rename_pkmn(
                rename_input.text(), name, individual_id, logger, refresh_callback
            ),
        )

        # Row 1: Action Buttons (Trade / Release)
        actions_layout = QHBoxLayout()
        actions_layout.addWidget(trade_pokemon_button)
        actions_layout.addWidget(free_pokemon_button)

        # Row 2: Rename (Input + Button)
        rename_layout = QHBoxLayout()
        rename_layout.addWidget(rename_input, 1)
        rename_button.setSizePolicy(
            QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed
        )
        rename_button.adjustSize()
        rename_layout.addWidget(rename_button, 0)

        layout.addLayout(actions_layout)
        layout.addLayout(rename_layout)

        return layout

    except Exception as e:
        show_warning_with_traceback(
            exception=e, message="Error occured in Pokémon Details Button:"
        )
        return QVBoxLayout()


def PokemonDetailsStats(
    detail_stats, growth_rate, level, remove_levelcap, language, friendship_bar_max=400,
    training=None,
):
    CompleteTable_layout = QVBoxLayout()
    CompleteTable_layout.addSpacing(15)
    # Stat colors
    stat_colors = {
        "hp": QColor(255, 0, 0),  # Red
        "atk": QColor(255, 165, 0),  # Orange
        "def": QColor(255, 255, 0),  # Yellow
        "spa": QColor(0, 0, 255),  # Blue
        "spd": QColor(0, 128, 0),  # Green
        "spe": QColor(255, 192, 203),  # Pink
        "total": QColor(168, 168, 167),  # Beige
        "xp": QColor(58, 155, 220),  # lightblue
        "friendship": QColor(255, 105, 180),  # Hot pink
        # Add any other stats that might appear
        "current_hp": QColor(200, 0, 0),  # Darker red
        "max_hp": QColor(255, 0, 0),  # Red
    }

    # custom font
    custom_font = load_custom_font(20, language)

    # Populate the table and create the stat bars
    # Use short names matching IV/EV to allow fitting in compact views
    display_names = {
        "hp": "HP",
        "atk": "Attack",
        "def": "Defense",
        "spa": "Sp. Atk",
        "spd": "Sp. Def",
        "spe": "Speed",
        "xp": "XP",
        "friendship": "Friendship",
    }

    for row, (stat, value) in enumerate(detail_stats.items()):
        # Skip unknown stats that are not in stat_colors
        if stat not in stat_colors:
            continue

        display_name = display_names.get(stat, stat.capitalize())
        stat_item2 = QLabel(display_name)
        max_width_stat_item = 200  # Used for BAR math, not label width anymore
        stat_item2.setFixedWidth(130)  # fits "Friendship" (it was cropped at 100)
        stat_item2.setAlignment(
            Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter
        )

        # Friendship is uncapped (it keeps climbing past the bar's threshold as a
        # "flex" stat), so a full bar alone is ambiguous. Mark the value with a ✓
        # once it has met/exceeded the threshold the bar fills at, so the player
        # can tell "full bar" means "requirement met" rather than just a high
        # number that happens to be clipped. Coerce defensively: a legacy/None
        # friendship must not blank out the whole details panel.
        if stat == "friendship":
            try:
                friendship_value = int(value)
            except (TypeError, ValueError):
                friendship_value = 0
        if stat == "friendship" and friendship_value >= int(friendship_bar_max):
            value_item2 = QLabel(f"{friendship_value} ✓")
            value_item2.setToolTip(
                "Friendship requirement reached (it keeps rising beyond this)."
            )
        else:
            value_item2 = QLabel(str(value))
        stat_item2.setFont(custom_font)
        value_item2.setFont(custom_font)
        value_item2.setFixedWidth(80)
        value_item2.setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )
        # Create a bar item
        bar_item2 = QLabel()
        if stat == "xp":
            experience = int(find_experience_for_level(growth_rate, level, True))
            value = int((int(value) / int(experience)) * max_width_stat_item)
        elif stat == "friendship":
            # Bar reads 100% exactly at the evolution threshold (bar_max).
            value = min(
                max_width_stat_item,
                int((friendship_value / max(1, friendship_bar_max)) * max_width_stat_item),
            )
        else:
            value = int(max_width_stat_item * (1 - exp(-value / max_width_stat_item)))
        pixmap2 = createStatBar(stat_colors.get(stat), value)
        # Convert the QPixmap to an QIcon
        icon = QIcon(pixmap2)
        # Set the QIcon as the background for the QLabel
        bar_item2.setPixmap(pixmap2)
        layout_row = QHBoxLayout()
        layout_row.setContentsMargins(0, 0, 0, 0)  # Tight layout
        layout_row.addStretch()  # Add stretch padding at start (Centers the content)
        layout_row.addWidget(stat_item2)
        layout_row.addWidget(value_item2)  # Value is now fixed width

        layout_row.addWidget(bar_item2)
        if training is not None:
            # Ankimon 2.5: "+" spends a training point on this stat's IV (other
            # rows get a blank of the same width so everything stays aligned)
            bar_item2.setPixmap(pixmap2.scaledToWidth(160))
            if stat in ("hp", "atk", "def", "spa", "spd", "spe"):
                _iv = int((training.get("iv") or {}).get(stat, 0) or 0)
                _max = int(training.get("max") or 31)
                if _iv >= _max:
                    # already the best it can be: say so (a "+" that can't be pressed looked broken)
                    plus = QLabel("MAX")
                    plus.setFixedSize(30, 16)
                    plus.setAlignment(Qt.AlignmentFlag.AlignCenter)
                    plus.setStyleSheet("color: #8ab4f8; font-size: 9px; font-weight: bold;")
                    plus.setToolTip("The %s IV is already %d - it can't go higher." % (display_name, _max))
                else:
                    plus = QPushButton("+")
                    plus.setFixedSize(30, 16)          # fits the stat rows
                    plus.setStyleSheet("QPushButton { padding: 0px; font-size: 12px; font-weight: bold; }"
                                       "QPushButton:disabled { color: #6b7280; border-color: #4b5563; }")
                    plus.setEnabled(int(training.get("points") or 0) > 0)
                    plus.setToolTip("Spend a training point: +1 to the %s IV (now %d / %d)."
                                    % (display_name, _iv, _max))
                    qconnect(plus.clicked, lambda _c=False, s=stat: training["train"](s))
                layout_row.addWidget(plus, 0, Qt.AlignmentFlag.AlignVCenter)
            else:
                _blank = QLabel("")
                _blank.setFixedSize(30, 16)
                layout_row.addWidget(_blank, 0, Qt.AlignmentFlag.AlignVCenter)
        layout_row.addStretch()  # Ensure alignment logic is identical
        stat_item2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        bar_item2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        CompleteTable_layout.addLayout(layout_row)

    _perfect = training is not None and all(
        int((training.get("iv") or {}).get(k, 0) or 0) >= int(training.get("max") or 31)
        for k in ("hp", "atk", "def", "spa", "spd", "spe"))
    if _perfect:
        # every IV at 31: a gold, glowing PERFECT in the game's pixel font
        tp = QLabel("PERFECT")
        tp.setFont(load_custom_font(28, language))
        tp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tp.setStyleSheet("color: #FFD54A;")
        try:
            from aqt.qt import QGraphicsDropShadowEffect
            _glow = QGraphicsDropShadowEffect()
            _glow.setBlurRadius(16)
            _glow.setOffset(0, 0)
            _glow.setColor(QColor(255, 176, 0, 220))
            tp.setGraphicsEffect(_glow)
        except Exception:
            pass
        tp.setToolTip("Every IV is 31 - as good as it gets.")
        CompleteTable_layout.addWidget(tp)
    elif training is not None:
        tp = QLabel("Training points: %d" % int(training.get("points") or 0))
        tp.setFont(custom_font)
        tp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tp.setToolTip("Your buddy earns one point for every %d cards you review (2 for a day's card "
                      "goal). Use + next to a stat to raise its IV by 1 (up to %d)."
                      % (int(training.get("per") or 50), int(training.get("max") or 31)))
        CompleteTable_layout.addWidget(tp)

    return CompleteTable_layout


def createStatBar(color, value):
    pixmap = QPixmap(200, 10)
    pixmap.fill(QColor(0, 0, 0, 0))  # RGBA where A (alpha) is 0 for full transparency

    # Default to gray if color is None
    if color is None:
        color = QColor(128, 128, 128)  # Gray

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # Draw bar in the background
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(0, 0, 0, 200))  # Semi-transparent black
    painter.drawRoundedRect(0, 0, 200, 10, 3, 3)

    # Draw the colored bar based on the value
    painter.setBrush(color)  # Now color is guaranteed to be a valid QColor
    painter.drawRoundedRect(0, 0, value, 10, 3, 3)

    painter.end()  # Important: end the painter to avoid memory leaks
    return pixmap


def create_iv_ev_tab_layout(
    values: dict[str, int], value_type: str, max_val: int, language: int
) -> QGridLayout:
    """
    Create a layout for displaying IV or EV values in a tab.

    Args:
        values: Dictionary of stat values (hp, atk, def, spa, spd, spe)
        value_type: "IV" or "EV" for display purposes
        max_val: Maximum value (31 for IV, 255 for EV)
        language: Language code for font loading

    Returns:
        QGridLayout containing the stat display
    """
    layout = QGridLayout()
    layout.setContentsMargins(0, 0, 0, 0)  # Remove default margins to use full space

    # --- Chart Section ---
    chart_color = (
        QColor(61, 125, 202, 150) if value_type == "IV" else QColor(255, 165, 0, 150)
    )  # Blue for IV, Orange for EV
    border_color = QColor(61, 125, 202) if value_type == "IV" else QColor(255, 165, 0)

    radar_chart = RadarChart(values, max_val, chart_color, border_color, language)

    # Add chart to center (row 0, col 0)
    layout.addWidget(radar_chart, 0, 0, Qt.AlignmentFlag.AlignCenter)

    # For EV, show total at top left of same cell (overlap)
    # This prevents the text from pushing the chart down/sideways
    if value_type == "EV":
        custom_font = load_custom_font(16, language)
        total_ev = sum(values.values())
        total_label = QLabel(f"TOTAL: {total_ev} / 510")
        total_label.setFont(custom_font)
        # Add margin for visual spacing
        total_label.setStyleSheet("margin-top: 5px; margin-left: 5px;")
        # Top-Left Alignment in the same cell
        layout.addWidget(
            total_label, 0, 0, Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft
        )

    # Ensure cell expands to fill space
    layout.setRowStretch(0, 1)
    layout.setColumnStretch(0, 1)

    return layout


class RadarChart(QWidget):
    def __init__(
        self, stats, max_value, fill_color, border_color, language, parent=None
    ):
        super().__init__(parent)
        self.stats = stats
        self.max_value = max_value if max_value > 0 else 1
        self.fill_color = fill_color
        self.border_color = border_color
        self.language = language
        # Minimum size to prevent text clipping
        self.setMinimumSize(340, 180)

        # Order: HP, Attack, Defense, Speed, Sp. Def, Sp. Atk
        # Clockwise starting from Top
        self.stat_keys = ["hp", "atk", "def", "spe", "spd", "spa"]
        self.display_names = {
            "hp": "HP",
            "atk": "Attack",
            "def": "Defense",
            "spe": "Speed",
            "spd": "Sp. Def",
            "spa": "Sp. Atk",
        }

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        rect = self.rect()
        # Shift center down to clear top buttons
        center = QPointF(rect.width() / 2, rect.height() / 2 + 5)

        # Radius calculation
        padding = 35
        radius = min(rect.width(), rect.height()) / 2 - padding

        # ensure radius is positive
        if radius < 10:
            radius = 10

        # Draw Background Hexagons (Grid)
        # 4 levels: 25%, 50%, 75%, 100%
        grid_pen = QPen(QColor(150, 150, 150, 100))  # Light gray transparent
        painter.setPen(grid_pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)

        for i in range(1, 5):
            r = radius * (i / 4.0)
            self._draw_hexagon(painter, center, r)

        # Draw Axis Lines
        painter.setPen(grid_pen)
        for i in range(6):
            angle_deg = -90 + (i * 60)
            angle_rad = math.radians(angle_deg)
            end_point = QPointF(
                center.x() + radius * math.cos(angle_rad),
                center.y() + radius * math.sin(angle_rad),
            )
            painter.drawLine(center, end_point)

        # Draw Data Polygon
        data_points = []
        for i, key in enumerate(self.stat_keys):
            val = self.stats.get(key, 0)
            # Cap value at max_value
            val = min(val, self.max_value)
            ratio = val / self.max_value

            r = radius * ratio
            angle_deg = -90 + (i * 60)
            angle_rad = math.radians(angle_deg)
            p = QPointF(
                center.x() + r * math.cos(angle_rad),
                center.y() + r * math.sin(angle_rad),
            )
            data_points.append(p)

        poly = QPolygonF(data_points)

        # Fill
        painter.setBrush(QBrush(self.fill_color))
        # Stroke
        pen = QPen(self.border_color)
        pen.setWidth(2)
        painter.setPen(pen)

        painter.drawPolygon(poly)

        # Draw Labels & Values
        # Increase Font Size
        text_color = self.palette().color(self.foregroundRole())
        painter.setPen(text_color)

        # Label font
        label_font = load_custom_font(13, self.language)
        label_font.setBold(True)
        painter.setFont(label_font)

        font_metrics = painter.fontMetrics()

        for i, key in enumerate(self.stat_keys):
            angle_deg = -90 + (i * 60)
            angle_rad = math.radians(angle_deg)

            # Position for label is radius + padding
            # We push it out a bit more
            label_radius = radius + 22

            lx = center.x() + label_radius * math.cos(angle_rad)
            ly = center.y() + label_radius * math.sin(angle_rad)

            # Manual tweaks to prevent overlap
            if key in ["def", "atk"]:
                lx += 15
            elif key in ["spd", "spa"]:
                lx -= 15

            text = self.display_names[key]
            val = self.stats.get(key, 0)

            # Draw Stat Name
            rect_width = 140
            rect_height = 50
            text_rect = QRectF(
                lx - rect_width / 2, ly - rect_height / 2, rect_width, rect_height
            )

            # Check for Max Value (IV=31, EV>=252)
            is_max = False
            if self.max_value == 31 and val == 31:  # IV Case
                is_max = True
            elif self.max_value > 100 and val >= 252:  # EV Case
                is_max = True

            if is_max:
                # Gold color for max values
                painter.setPen(QColor(218, 165, 32))
            else:
                painter.setPen(text_color)

            painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, f"{text}\n{val}")

    def _draw_hexagon(self, painter, center, radius):
        points = []
        for i in range(6):
            angle_deg = -90 + (i * 60)
            angle_rad = math.radians(angle_deg)
            p = QPointF(
                center.x() + radius * math.cos(angle_rad),
                center.y() + radius * math.sin(angle_rad),
            )
            points.append(p)
        painter.drawPolygon(QPolygonF(points))


def _create_iv_ev_bar(color: QColor, filled_width: int, max_width: int) -> QPixmap:
    """Create a colored bar pixmap for IV/EV display."""
    pixmap = QPixmap(max_width, 10)
    pixmap.fill(QColor(0, 0, 0, 0))  # Transparent background

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)

    # Background bar - same color as Stats bar
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(0, 0, 0, 200))  # Semi-transparent black (same as Stats)
    painter.drawRoundedRect(0, 0, max_width, 10, 3, 3)

    # Filled portion
    if filled_width > 0:
        painter.setBrush(color)
        painter.drawRoundedRect(0, 0, filled_width, 10, 3, 3)

    painter.end()
    return pixmap


def attack_details_window(attacks):
    window = QDialog()
    window.setWindowIcon(QIcon(str(icon_path)))
    layout = QVBoxLayout()
    # HTML content
    html_content = attack_details_window_template
    # Loop through the list of attacks and add them to the HTML content
    for attack in attacks:
        move = _lookup_move_data(attack)
        display_name = format_move_name(attack)
        html_content += f"""
        <tr>
          <td class="move-name">{display_name}</td>
          <td><img src="{type_icon_path(move["type"])}" alt="{move["type"]}"/></td>
          <td><img src="{move_category_path(move["category"].lower())}" alt="{move["category"]}"/></td>
          <td class="basePower">{move["basePower"]}</td>
          <td class="no-accuracy">{move["accuracy"]}</td>
          <td>{move["pp"]}</td>
          <td>{move["shortDesc"]}</td>
        </tr>
        """
    html_content += attack_details_window_template_end

    # Create a QLabel to display the HTML content
    label = QLabel(html_content)
    label.setAlignment(
        Qt.AlignmentFlag.AlignLeft
    )  # Align the label's content to the top
    label.setScaledContents(True)  # Enable scaling of the pixmap

    layout.addWidget(label)
    window.setLayout(layout)
    window.exec()


def remember_attack_details_window(individual_id, attack_set, all_attacks, logger, on_remember=None):
    """on_remember(move): what a "Remember" button does instead of remember_attack
    (the Scaled Moves block passes remember_scaled_attack - same window, other list)."""
    window = QDialog()
    window.setWindowIcon(QIcon(str(icon_path)))
    outer_layout = QVBoxLayout(window)
    scroll_area = QScrollArea()
    scroll_area.setWidgetResizable(True)
    content_widget = QWidget()
    # the table and its buttons keep their own height together; extra window space
    # goes below, so a short list's buttons stay level with their rows on resize
    _rows_col = QVBoxLayout(content_widget)
    _rows = QWidget()
    layout = QHBoxLayout(_rows)
    _rows_col.addWidget(_rows)
    _rows_col.addStretch(1)
    html_content = remember_attack_details_window_template
    for attack in all_attacks:
        move = find_details_move(attack) or _lookup_move_data(attack)
        html_content += f"""
        <tr>
          <td class="move-name">{format_move_name(attack)}</td>
          <td><img src="{type_icon_path(move["type"])}" alt="{move["type"]}"/></td>
          <td><img src="{move_category_path(move["category"].lower())}" alt="{move["category"]}"/></td>
          <td class="basePower">{move["basePower"]}</td>
          <td class="no-accuracy">{move["accuracy"]}</td>
          <td>{move["pp"]}</td>
          <td>{move["shortDesc"]}</td>
        </tr>
        """
    html_content += remember_attack_details_window_template_end
    label = QLabel(html_content)
    label.setAlignment(Qt.AlignmentFlag.AlignLeft)
    label.setScaledContents(True)
    attack_layout = QVBoxLayout()
    for attack in all_attacks:
        remember_attack_button = QPushButton(f"Remember {attack}")
        qconnect(
            remember_attack_button.clicked,
            (lambda checked, a=attack: on_remember(a)) if on_remember else
            (lambda checked, a=attack: remember_attack(individual_id, attack_set, a, logger)),
        )
        attack_layout.addWidget(remember_attack_button)
    attack_layout_widget = QWidget()
    attack_layout_widget.setLayout(attack_layout)
    layout.addWidget(label)
    layout.addWidget(attack_layout_widget)
    scroll_area.setWidget(content_widget)
    outer_layout.addWidget(scroll_area)
    window.resize(1000, 400)
    window.exec()


def forget_attack_details_window(
    individual_id: int, attack_set: list[str], logger: "InfoLogger.ShowInfoLogger"
) -> None:
    """
    Creates a window that will allow the user to erase moves from a Pokémon.

    Args:
        id (int): The Pokémon's identifier.
        attack_set (list[str]): The Pokémon's move set.
        logger: Logger object that can log info and display windows containing messages.

    Returns:
        None
    """
    window = QDialog()
    window.setWindowIcon(QIcon(str(icon_path)))
    outer_layout = QVBoxLayout(window)
    scroll_area = QScrollArea()
    scroll_area.setWidgetResizable(True)
    content_widget = QWidget()
    layout = QHBoxLayout(content_widget)
    html_content = remember_attack_details_window_template
    for attack in attack_set:
        move = _lookup_move_data(attack)
        display_name = format_move_name(attack)
        html_content += f"""
        <tr>
          <td class="move-name">{display_name}</td>
          <td><img src="{type_icon_path(move["type"])}" alt="{move["type"]}"/></td>
          <td><img src="{move_category_path(move["category"].lower())}" alt="{move["category"]}"/></td>
          <td class="basePower">{move["basePower"]}</td>
          <td class="no-accuracy">{move["accuracy"]}</td>
          <td>{move["pp"]}</td>
          <td>{move["shortDesc"]}</td>
        </tr>
        """
    html_content += remember_attack_details_window_template_end
    label = QLabel(html_content)
    label.setAlignment(Qt.AlignmentFlag.AlignLeft)
    label.setScaledContents(True)
    attack_layout = QVBoxLayout()
    for attack in attack_set:
        forget_attack_button = QPushButton(f"Forget {attack}")

        def _do_forget(checked=False, a=attack):
            # Close after forgetting. The table and buttons are built once
            # before exec(), so without this the move stays on screen and a
            # second click reports "does not know <move>" - which reads as
            # the feature being broken when the write actually succeeded.
            forget_attack(individual_id, attack_set, a, logger)
            window.accept()

        qconnect(forget_attack_button.clicked, _do_forget)
        attack_layout.addWidget(forget_attack_button)
    attack_layout_widget = QWidget()
    attack_layout_widget.setLayout(attack_layout)
    layout.addWidget(label)
    layout.addWidget(attack_layout_widget)
    scroll_area.setWidget(content_widget)
    outer_layout.addWidget(scroll_area)
    window.resize(1000, 400)
    window.exec()


def remember_attack(
    individual_id: str, attacks: list[str], new_attack: str, logger: ShowInfoLogger
):
    """Learn a new attack using database."""
    db = mw.ankimon_db
    
    if new_attack in attacks:
        logger.log_and_showinfo("warning", "Your Pokémon already knows this move!")
        return

    pokemon_data = db.get_pokemon(individual_id)
    if not pokemon_data:
        logger.log_and_showinfo("warning", "Pokémon not found!")
        return

    attacks = pokemon_data["attacks"]
    if new_attack:
        msg = f"Your {_pname(pokemon_data['name'])} can learn a new attack !"
        if len(attacks) < 4:
            attacks.append(new_attack)
            msg += f"\n Your {_pname(pokemon_data['name'])} has learned {new_attack} !"
            logger.log_and_showinfo("info", f"{msg}")
        else:
            dialog = AttackDialog(attacks, new_attack)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                selected_attack = dialog.selected_attack
                try:
                    index_to_replace = attacks.index(selected_attack)
                    attacks[index_to_replace] = new_attack
                    logger.log_and_showinfo("info", f"Replaced '{selected_attack}' with '{new_attack}'")
                except ValueError:
                    logger.log_and_showinfo("info", f"{new_attack} will be discarded.")
            else:
                logger.log_and_showinfo("info", f"{new_attack} will be discarded.")
    
    pokemon_data["attacks"] = attacks
    db.save_pokemon(pokemon_data)

    # Also update main_pokemon if this is the main pokemon
    main_pokemon = db.get_main_pokemon()
    if main_pokemon and main_pokemon.get("individual_id") == individual_id:
        main_pokemon["attacks"] = attacks
        db.save_main_pokemon(main_pokemon)
        # Refresh the in-memory singleton too, or wild battles keep using the
        # old moveset until Anki restarts. update_main_pokemon mutates in
        # place, so every module holding the reference sees it.
        try:
            from ..functions.update_main_pokemon import update_main_pokemon
            from ..singletons import main_pokemon as _live_main
            update_main_pokemon(_live_main)
        except Exception:
            pass


def remember_scaled_attack(individual_id: str, region: str, new_attack: str, logger: ShowInfoLogger):
    """remember_attack for a Pokemon's scaled moves in `region` (wild_menus Scaled
    Moves, functions/move_seal.py): same messages and replace dialog; its
    full-level moveset isn't touched."""
    db = mw.ankimon_db
    pokemon_data = db.get_pokemon(individual_id)
    if not pokemon_data:
        logger.log_and_showinfo("warning", "Pokémon not found!")
        return
    scaled = dict(pokemon_data.get("scaled_moves") or {})
    attacks = list(scaled.get(region) or [])
    if new_attack in attacks:
        logger.log_and_showinfo("warning", "Your Pokémon already knows this move!")
        return
    msg = f"Your {_pname(pokemon_data['name'])} can learn a new attack !"
    if len(attacks) < 4:
        attacks.append(new_attack)
        msg += f"\n Your {_pname(pokemon_data['name'])} has learned {new_attack} !"
        logger.log_and_showinfo("info", f"{msg}")
    else:
        dialog = AttackDialog(attacks, new_attack)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            selected_attack = dialog.selected_attack
            try:
                attacks[attacks.index(selected_attack)] = new_attack
                logger.log_and_showinfo("info", f"Replaced '{selected_attack}' with '{new_attack}'")
            except ValueError:
                logger.log_and_showinfo("info", f"{new_attack} will be discarded.")
        else:
            logger.log_and_showinfo("info", f"{new_attack} will be discarded.")
    scaled[region] = attacks
    pokemon_data["scaled_moves"] = scaled
    db.save_pokemon(pokemon_data)


def forget_attack(
    individual_id: int,
    attacks: list[str],
    attack_to_forget: str,
    logger: ShowInfoLogger,
) -> None:
    """Forget a move using database."""
    db = mw.ankimon_db

    pokemon_data = db.get_pokemon(individual_id)
    if not pokemon_data:
        logger.log_and_showinfo("warning", "Pokémon not found!")
        return

    attacks = pokemon_data["attacks"]
    if attack_to_forget in attacks:
        if len(attacks) > 1:
            attacks.remove(attack_to_forget)
            msg = f"Your {_pname(pokemon_data['name'])} forgot {attack_to_forget}."
            logger.log_and_showinfo("info", f"{msg}")
        else:
            msg = f"Your {_pname(pokemon_data['name'])} only knows this move, you can't forget it!"
            logger.log_and_showinfo("info", f"{msg}")
    else:
        msg = f"Your {_pname(pokemon_data['name'])} does not know {attack_to_forget}."
        logger.log_and_showinfo("info", f"{msg}")
    
    pokemon_data["attacks"] = attacks
    db.save_pokemon(pokemon_data)

    # Also update main_pokemon if this is the main pokemon
    main_pokemon = db.get_main_pokemon()
    if main_pokemon and main_pokemon.get("individual_id") == individual_id:
        main_pokemon["attacks"] = attacks
        db.save_main_pokemon(main_pokemon)

    # Wild battles pick moves from the LIVE buddy object. Keep it in step so
    # a forgotten move is gone immediately, not only after an Anki restart.
    try:
        from ..singletons import main_pokemon as _live_main
        if getattr(_live_main, "individual_id", None) == individual_id:
            _live_main.attacks = list(attacks)
    except Exception:
        pass


def tm_attack_details_window(
    id: int,
    individual_id: str,
    current_pokemon_moveset: list[str],
    logger: ShowInfoLogger,
) -> None:
    """
    Creates a window that will allow the user to learn TM moves.

    Args:
        id (int): The Pokémon's identifier.
        individual_id (str): The Pokémon's unique identifier.
        current_pokemon_moveset (list[str]): The moves that the Pokémon currently knows.
        logger: Logger object that can log info and display windows containing messages.

    Returns:
        None
    """
    window = QDialog()
    window.setWindowIcon(QIcon(str(icon_path)))
    layout = QHBoxLayout()
    window.setWindowTitle("Learn TM Move")  # Optional: Set a window title
    # Outer layout contains everything
    outer_layout = QVBoxLayout(window)

    # Create a scroll area that will contain our main layout
    scroll_area = QScrollArea()
    scroll_area.setWidgetResizable(True)

    # Main widget that contains the content
    content_widget = QWidget()
    layout = QHBoxLayout(content_widget)  # The main layout is now set on this widget

    # HTML content
    html_content = remember_attack_details_window_template
    from pathlib import Path

    with open(pokemon_tm_learnset_path, "r") as f:
        pokemon_tm_learnset = json.load(f)

    pokemon_name = search_pokedex_by_id(id)
    tm_learnset = pokemon_tm_learnset.get(
        pokemon_name, []
    )  # TMs that can be learnt by the Pokemon
    
    # Get owned TMs from database
    db = mw.ankimon_db
    all_items = db.get_all_items()
    owned_tms = [item["item_name"] for item in all_items if (item.get("extra_data") or {}).get("type") == "TM"]
    attack_set = [tm for tm in tm_learnset if tm in owned_tms]

    # Loop through the list of attacks and add them to the HTML content
    for attack in attack_set:
        move = find_details_move(attack) or _lookup_move_data(attack)
        display_name = format_move_name(attack)

        html_content += f"""
        <tr>
          <td class="move-name">{display_name}</td>
          <td><img src="{type_icon_path(move["type"])}" alt="{move["type"]}"/></td>
          <td><img src="{move_category_path(move["category"].lower())}" alt="{move["category"]}"/></td>
          <td class="basePower">{move["basePower"]}</td>
          <td class="no-accuracy">{move["accuracy"]}</td>
          <td>{move["pp"]}</td>
          <td>{move["shortDesc"]}</td>
        </tr>
        """

    html_content += remember_attack_details_window_template_end

    # Create a QLabel to display the HTML content
    label = QLabel(html_content)
    label.setAlignment(
        Qt.AlignmentFlag.AlignLeft
    )  # Align the label's content to the top
    label.setScaledContents(True)  # Enable scaling of the pixmap
    attack_layout = QVBoxLayout()
    for attack in attack_set:
        move = find_details_move(attack)
        learn_attack_button = QPushButton(f"Learn {attack}")  # add Details to Moves
        learn_attack_button.clicked.connect(
            lambda checked, a=attack: (
                remember_attack(  # We can use "remember_attack()" because the process is the same
                    individual_id, current_pokemon_moveset, a, logger
                )
            )
        )
        attack_layout.addWidget(learn_attack_button)
    attack_layout_widget = QWidget()
    attack_layout_widget.setLayout(attack_layout)
    # Add the label and button layout widget to the main layout
    layout.addWidget(label)
    layout.addWidget(attack_layout_widget)

    # Set the main widget with content as the scroll area's widget
    scroll_area.setWidget(content_widget)

    # Add the scroll area to the outer layout
    outer_layout.addWidget(scroll_area)

    window.setLayout(outer_layout)
    window.resize(1000, 400)  # Optional: Set a default size for the window
    window.exec()


def rename_pkmn(
    nickname: str,
    pkmn_name: str,
    individual_id: str,
    logger: ShowInfoLogger,
    refresh_callback,
):
    """Rename a Pokémon using database."""
    db = mw.ankimon_db
    
    try:
        pokemon = db.get_pokemon(individual_id)
        if pokemon is not None:
            pokemon["nickname"] = nickname
            db.save_pokemon(pokemon)
            logger.log_and_showinfo(
                "info",
                f"Your {_pname(pkmn_name)} has been renamed to {nickname}!",
            )
            refresh_callback()
        else:
            showWarning("Pokémon not found.")
    except Exception as e:
        show_warning_with_traceback(
            parent=mw, exception=e, message=f"An error occurred: {e}"
        )


def PokemonFree(
    individual_id: str, name: str, logger: ShowInfoLogger, refresh_callback
):
    """Release a Pokémon using database."""
    
    # Confirmation dialog
    reply = QMessageBox.question(
        None,
        "Confirm Release",
        f"Are you sure you want to release {name}?",
        QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        QMessageBox.StandardButton.No,
    )

    if reply == QMessageBox.StandardButton.No:
        logger.log_and_showinfo("info", "Release cancelled.")
        return

    # Check if the Pokémon is the main pokemon
    main_pokemon = mw.ankimon_db.get_main_pokemon()
    if main_pokemon and main_pokemon.get("individual_id") == individual_id:
        logger.log_and_showinfo("info", "You can't free your Main Pokémon!")
        return

    # Get the pokemon from database
    pokemon_to_release = mw.ankimon_db.get_pokemon(individual_id)
    if not pokemon_to_release:
        logger.log_and_showinfo("info", "No Pokémon found with the specified ID.")
        refresh_callback()
        return

    # Save important stats to history before release
    from datetime import datetime
    history_data = {
        "id": pokemon_to_release.get("id"),
        "name": pokemon_to_release.get("name"),
        "shiny": pokemon_to_release.get("shiny", False),
        "pokemon_defeated": pokemon_to_release.get("pokemon_defeated", 0),
        "individual_id": pokemon_to_release.get("individual_id"),
        "released_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    # Add to history via database
    if mw.ankimon_db.add_to_history(history_data):
        pass  # Success
    else:
        logger.log_and_showinfo("error", f"Failed to add {name} to history.")
    
    # If this Pokémon is the current XP-Share target, clear the setting before
    # it disappears from the DB. Otherwise the dangling individual_id would make
    # xp_share_gain_exp look up a now-missing Pokémon and crash on the next
    # review. str() guards against any id type mismatch in the compare.
    settings_obj = getattr(mw, "settings_obj", None)
    if settings_obj is not None and str(settings_obj.get("trainer.xp_share")) == str(individual_id):
        settings_obj.set("trainer.xp_share", None)

    # Delete from database
    mw.ankimon_db.delete_pokemon(individual_id)
    logger.log_and_showinfo("info", f"{_pname(name)} has been let free.")

    refresh_callback()


def _pname(n):
    """Real Pokémon name for display ("Iron Hands", "Mr. Mime")."""
    try:
        from ..functions.pokedex_functions import display_name
        return display_name(n)
    except Exception:
        s = str(n or "")
        return s[:1].upper() + s[1:]


def _cap1(s):
    """Capitalise the first letter only (keeps "Iron Hands", "Ho-Oh")."""
    s = str(s or "")
    return s[:1].upper() + s[1:]
