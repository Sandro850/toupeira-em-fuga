import pygame as pg
import random
import sys
from collections import deque

# ===================== DIREÇÕES E CORES =====================
DIRS = ["N", "E", "S", "W"]
OPP  = {"N": "S", "E": "W", "S": "N", "W": "E"}
VEC  = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}

COL_BG=(24,24,28); COL_GRID=(58,58,66)
COL_CARD=(246,246,240); COL_WALL=(35,35,42)
COL_TUNNEL=(24,28,34); COL_OK=(70,210,125); COL_BAD=(225,75,75)
COL_TEXT=(235,235,240); COL_INFO=(38,38,44); COL_HAND=(32,32,38); COL_SEL=(80,170,255)
COL_BTN=(72,120,92); COL_BTN_OFF=(58,58,64); COL_BTN_TXT=(245,245,245)
COL_MOLE=(215,65,65)
COL_SPSEL=(250,220,80)

GRID_W, GRID_H = 13, 11
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 820
TILE = 56
TOP_BAR_H = 60
HAND_H = 130
MARGIN = 24
FPS = 60
HAND_FAZENDEIRO = 5
HAND_TOUPEIRA = 5  # 3 normais + 2 especiais
lang = "pt"

TEXTS = {
    "pt": {
        "game_title": "Toupeira em Fuga",
        "choose_mode": "Toupeira em Fuga — Escolha o modo",
        "solo": "Solo",
        "duel": "Duelo",
        "turn": "Turno",
        "farmer": "Fazendeiro",
        "mole": "Toupeira",
        "farmer_turn": "Vez do Fazendeiro",
        "mole_turn": "Vez da Toupeira",
        "buy": "Comprar",
        "menu": "Menu",
        "settings": "Config",
        "settings_title": "Configurações",
        "language": "Idioma",
        "portuguese": "Português",
        "english": "English",
        "help": "Ajuda",
        "how_to_play": "Como jogar",
        "victory": "Vitória! Todas as saídas fechadas.",
        "game_over": "Game Over",
        "exits": "Saídas",
        "deck": "Deck",
        "turns": "Turnos",
        "r_restart": "R reinicia",
        "m_menu": "M menu",
        "h_help": "H ajuda",
        "h_close_help": "H fecha ajuda",
        "f11_fullscreen": "F11 tela cheia",
        "language_hint": "L idioma",
        "close": "Fechar",
        "level_solo": "Nível 1 — Solo",
        "level_duel": "Nível 2 — Duelo 1×1",
        "shortcuts": "Atalhos",
        "select_card": "1-5 seleciona uma carta da mão.",
        "goal": "Objetivo: construir túneis conectados a partir do centro.",
        "fit_rule": "Cada carta só entra se encaixar perfeitamente nas aberturas vizinhas.",
        "rotate": "Botão direito gira a carta selecionada.",
        "place": "Clique no tabuleiro para colocar a carta.",
        "buy_rule": "Comprar só fica ativo quando não existe jogada válida.",
        "solo_goal": "Solo: vença fechando todas as saídas abertas.",
        "duel_goal": "Duelo: Fazendeiro fecha saídas; Toupeira mantém uma saída aberta.",
        "mole_specials": "Toupeira: P usa Buraco escondido; T usa Escavação rápida.",
        "enter_confirm": "Enter confirma Escavação rápida.",
        "no_valid_play": "Sem jogada válida. Espaço compra.",
        "hidden_hole": "Buraco escondido: clique numa galeria com vizinho vazio.",
        "quick_dig": "Escavação rápida: selecione até 2 cartas e confirme com Enter.",
        "no_play_after_buy": "Sem jogada mesmo após comprar; monte esgotado.",
        "empty_deck": "Monte vazio e nenhuma jogada possível.",
        "stuck_no_cards": "Travou sem cartas úteis.",
        "farmer_wins": "Fazendeiro venceu: fechou todas as saídas.",
        "mole_wins": "Toupeira venceu: manteve uma saída aberta até o fim do deck.",
    },
    "en": {
        "game_title": "Mole Escape",
        "choose_mode": "Mole Escape — Choose mode",
        "solo": "Solo",
        "duel": "Duel",
        "turn": "Turn",
        "farmer": "Farmer",
        "mole": "Mole",
        "farmer_turn": "Farmer's turn",
        "mole_turn": "Mole's turn",
        "buy": "Draw",
        "menu": "Menu",
        "settings": "Settings",
        "settings_title": "Settings",
        "language": "Language",
        "portuguese": "Português",
        "english": "English",
        "help": "Help",
        "how_to_play": "How to play",
        "victory": "Victory! All exits are closed.",
        "game_over": "Game Over",
        "exits": "Exits",
        "deck": "Deck",
        "turns": "Turns",
        "r_restart": "R restart",
        "m_menu": "M menu",
        "h_help": "H help",
        "h_close_help": "H closes help",
        "f11_fullscreen": "F11 fullscreen",
        "language_hint": "L language",
        "close": "Close",
        "level_solo": "Level 1 — Solo",
        "level_duel": "Level 2 — 1v1 Duel",
        "shortcuts": "Shortcuts",
        "select_card": "1-5 selects a card from your hand.",
        "goal": "Goal: build connected tunnels from the center.",
        "fit_rule": "A card can be placed only when all neighboring openings match.",
        "rotate": "Right-click rotates the selected card.",
        "place": "Click the board to place the card.",
        "buy_rule": "Draw is enabled only when there is no valid move.",
        "solo_goal": "Solo: win by closing all open exits.",
        "duel_goal": "Duel: Farmer closes exits; Mole keeps one exit open.",
        "mole_specials": "Mole: P uses Hidden Hole; T uses Quick Dig.",
        "enter_confirm": "Enter confirms Quick Dig.",
        "no_valid_play": "No valid move. Press Space or Draw.",
        "hidden_hole": "Hidden Hole: click a tunnel with an empty neighbor.",
        "quick_dig": "Quick Dig: select up to 2 cards and press Enter.",
        "no_play_after_buy": "No valid move after drawing; deck is empty.",
        "empty_deck": "Deck empty and no valid move.",
        "stuck_no_cards": "Stuck with no useful cards.",
        "farmer_wins": "Farmer wins: all exits are closed.",
        "mole_wins": "Mole wins: kept an exit open until the deck ended.",
    },
}

def tr(key):
    return TEXTS[lang][key]

def toggle_lang():
    global lang
    lang = "en" if lang == "pt" else "pt"

def set_lang(code):
    global lang
    lang = code

def turn_label(turn):
    return tr("farmer") if turn == "FAZENDEIRO" else tr("mole")

# ===================== LAYOUT FIXO =====================
def calc_layout():
    board_w = GRID_W * TILE
    board_h = GRID_H * TILE
    board_x = (WINDOW_WIDTH - board_w) // 2
    board_y = TOP_BAR_H + 12
    hand_x = 0
    hand_y = WINDOW_HEIGHT - HAND_H + 16

    return {
        "TILE": TILE,
        "BOARD_X": board_x,
        "BOARD_Y": board_y,
        "BOARD_W": board_w,
        "BOARD_H": board_h,
        "TOP_H": TOP_BAR_H,
        "HAND_X": hand_x,
        "HAND_Y": hand_y,
        "HAND_H": HAND_H,
        "W": WINDOW_WIDTH,
        "H": WINDOW_HEIGHT,
    }

# ===================== CARTAS =====================
# Normais (compartilhadas)
LIB = [
    {"id":"STRAIGHT_NS","pairs":[("N","S")],"w":10},
    {"id":"STRAIGHT_EW","pairs":[("E","W")],"w":10},
    {"id":"CURVE_NE","pairs":[("N","E")],"w":8},
    {"id":"CURVE_ES","pairs":[("E","S")],"w":8},
    {"id":"CURVE_SW","pairs":[("S","W")],"w":8},
    {"id":"CURVE_WN","pairs":[("W","N")],"w":8},
    {"id":"T_NES","pairs":[("N","E"),("E","S"),("S","N")],"w":5},
    {"id":"T_ESW","pairs":[("E","S"),("S","W"),("W","E")],"w":5},
    {"id":"T_SWN","pairs":[("S","W"),("W","N"),("N","S")],"w":5},
    {"id":"T_WNE","pairs":[("W","N"),("N","E"),("E","W")],"w":5},
    {"id":"DEAD_N","pairs":[("N","N")],"w":5},
    {"id":"DEAD_E","pairs":[("E","E")],"w":5},
    {"id":"DEAD_S","pairs":[("S","S")],"w":5},
    {"id":"DEAD_W","pairs":[("W","W")],"w":5},
]

# Especiais da toupeira
SPECIALS = [
    {"id":"PA", "name":"Buraco escondido", "desc":"Abre uma nova saída em uma galeria já existente", "key":"P"},
    {"id":"TROCA", "name":"Escavação rápida", "desc":"Troca até 2 cartas da mão com o baralho", "key":"T"},
]

def rot_dir(d, r): return DIRS[(DIRS.index(d)+r)%4]
def rot_pairs(pairs, r): return [(rot_dir(a,r), rot_dir(b,r)) for a,b in pairs]

class Card:
    def __init__(self, base_pairs, rot=0, cid="", special=None):
        self.base_pairs = tuple(base_pairs)
        self.rot = rot % 4
        self.id = cid
        self.special = special  # None ou dict de SPECIALS

    @property
    def pairs(self): return rot_pairs(self.base_pairs, self.rot)

    @property
    def ports(self):
        if self.special:  # especiais não têm pares de túnel
            return set()
        s=set()
        for a,b in self.pairs: s.add(a); s.add(b)
        return s

    def rotated(self):
        if self.special: return self  # especiais não giram
        return Card(self.base_pairs, self.rot+1, self.id)

def make_deck(seed=None):
    rnd = random.Random(seed)
    pool=[]
    for c in LIB: pool += [c]*c["w"]
    rnd.shuffle(pool)
    return [Card(c["pairs"], 0, c["id"]) for c in pool]

def make_mole_specials(seed=None, n=2):
    rnd = random.Random(seed)
    picks = rnd.sample(SPECIALS, k=min(n, len(SPECIALS)))
    return [Card([], 0, f"SP_{p['id']}", special=p) for p in picks]

# ===================== TABULEIRO =====================
class Board:
    def __init__(self,w,h):
        self.w,self.h=w,h
        self.cells={}
        self.open=set()
        self.turns=0
        self.start=(w//2, h//2)

    def inb(self,x,y): return 0<=x<self.w and 0<=y<self.h
    def neigh(self,x,y):
        for d in DIRS:
            dx,dy=VEC[d]; yield d,x+dx,y+dy

    def main_component_cells(self):
        if self.start not in self.cells: return set()
        vis=set(); q=deque([self.start])
        while q:
            x,y=q.popleft()
            if (x,y) in vis: continue
            vis.add((x,y))
            c=self.cells[(x,y)]
            for side,nx,ny in self.neigh(x,y):
                nb=self.cells.get((nx,ny))
                if not nb: continue
                if (side in c.ports) and (OPP[side] in nb.ports):
                    q.append((nx,ny))
        return vis

    def can_place(self,x,y,card):
        if card.special:  # especiais não colocam no grid
            return False
        if not self.inb(x,y) or (x,y) in self.cells: return False
        touches=False; touches_main=False
        main = self.main_component_cells()
        for side,nx,ny in self.neigh(x,y):
            nb=self.cells.get((nx,ny))
            if not nb: continue
            me_has = side in card.ports
            nb_has = OPP[side] in nb.ports
            if me_has != nb_has: return False
            if me_has and nb_has:
                touches=True
                if (nx,ny) in main: touches_main=True
        return touches and touches_main

    def place(self,x,y,card):
        if not self.can_place(x,y,card): return False
        self.cells[(x,y)] = Card(card.base_pairs, card.rot, card.id)
        self.turns += 1
        self._update_open_after(x,y)
        return True

    def _update_open_after(self,x,y):
        c=self.cells[(x,y)]
        for side in DIRS:
            if side not in c.ports:
                self.open.discard((x,y,side)); continue
            nx,ny = x+VEC[side][0], y+VEC[side][1]
            nb=self.cells.get((nx,ny))
            if nb and OPP[side] in nb.ports:
                self.open.discard((x,y,side)); self.open.discard((nx,ny,OPP[side]))
            else:
                self.open.add((x,y,side))
        for side,nx,ny in self.neigh(x,y):
            nb=self.cells.get((nx,ny))
            if not nb: continue
            if (OPP[side] in nb.ports) and (side in c.ports):
                self.open.discard((nx,ny,OPP[side])); self.open.discard((x,y,side))

    def all_closed(self): return len(self.open)==0

# ===================== DESENHO =====================
def draw_card(surf, x, y, card, TILE, *, ghost=False, ok=True, selected=False, sp_selected=False):
    r=pg.Rect(x,y,TILE,TILE)
    pg.draw.rect(surf, COL_CARD, r, border_radius=10)
    pg.draw.rect(surf, COL_WALL, r, width=3, border_radius=10)
    if selected: pg.draw.rect(surf, COL_SEL, r.inflate(8,8), width=2, border_radius=12)
    if sp_selected: pg.draw.rect(surf, COL_SPSEL, r.inflate(12,12), width=2, border_radius=14)
    cx,cy=x+TILE//2, y+TILE//2
    rail = max(18, TILE//5)
    col = COL_OK if (ghost and ok) else (COL_BAD if ghost else COL_TUNNEL)

    if card.special:
        label = card.special["id"]
        txt = pg.font.SysFont(None, max(28, TILE//3)).render(label, True, (25,25,25))
        pg.draw.circle(surf, (250,220,80), (cx,cy), max(24, TILE//3))
        surf.blit(txt, (cx-txt.get_width()//2, cy-txt.get_height()//2))
    else:
        for side in card.ports:
            if side=="N": pg.draw.line(surf,col,(cx,cy),(cx,y+6),rail)
            if side=="S": pg.draw.line(surf,col,(cx,cy),(cx,y+TILE-6),rail)
            if side=="E": pg.draw.line(surf,col,(cx,cy),(x+TILE-6,cy),rail)
            if side=="W": pg.draw.line(surf,col,(cx,cy),(x+6,cy),rail)
        pg.draw.circle(surf,col,(cx,cy),max(7, rail//2))

def draw_grid(surf, TILE, board_x, board_y):
    for gx in range(GRID_W+1):
        x=board_x+gx*TILE; pg.draw.line(surf,COL_GRID,(x,board_y),(x,board_y+GRID_H*TILE),1)
    for gy in range(GRID_H+1):
        y=board_y+gy*TILE; pg.draw.line(surf,COL_GRID,(board_x,y),(board_x+GRID_W*TILE,y),1)

def grid_px(gx,gy,TILE, board_x, board_y): return board_x+gx*TILE, board_y+gy*TILE

def hand_rects(layout, TILE, hand_size):
    slots=[]
    gap=14
    sx=MARGIN
    y=layout["HAND_Y"] + max(12, (layout["HAND_H"] - TILE)//2)
    for i in range(hand_size): slots.append(pg.Rect(sx+i*(TILE+gap), y, TILE, TILE))
    return slots

def buy_button_rect(layout):
    return pg.Rect(layout["W"] - MARGIN - 150, layout["HAND_Y"] + 38, 150, 56)

def menu_button_rect(layout):
    return pg.Rect(layout["W"] - MARGIN - 284, layout["HAND_Y"] + 38, 120, 56)

def settings_button_rect(layout):
    return pg.Rect(layout["W"] - MARGIN - 418, layout["HAND_Y"] + 38, 120, 56)

def draw_buy_button(surf, layout, font, enabled):
    rect = buy_button_rect(layout)
    pg.draw.rect(surf, COL_BTN if enabled else COL_BTN_OFF, rect, border_radius=8)
    pg.draw.rect(surf, (92,92,102), rect, width=2, border_radius=8)
    label = font.render(tr("buy"), True, COL_BTN_TXT if enabled else (180,180,186))
    surf.blit(label, (rect.centerx - label.get_width()//2, rect.centery - label.get_height()//2))
    return rect

def draw_menu_button(surf, layout, font):
    rect = menu_button_rect(layout)
    pg.draw.rect(surf, (74,86,116), rect, border_radius=8)
    pg.draw.rect(surf, (100,108,138), rect, width=2, border_radius=8)
    label = font.render(tr("menu"), True, COL_BTN_TXT)
    surf.blit(label, (rect.centerx - label.get_width()//2, rect.centery - label.get_height()//2))
    return rect

def draw_settings_button(surf, layout, font):
    rect = settings_button_rect(layout)
    pg.draw.rect(surf, (86,82,118), rect, border_radius=8)
    pg.draw.rect(surf, (116,110,148), rect, width=2, border_radius=8)
    label = font.render(tr("settings"), True, COL_BTN_TXT)
    surf.blit(label, (rect.centerx - label.get_width()//2, rect.centery - label.get_height()//2))
    return rect

def draw_turn_indicator(surf, layout, font, turn):
    rect = pg.Rect(390, layout["HAND_Y"] + 38, 350, 56)
    if turn == "FAZENDEIRO":
        bg = (86, 116, 78)
        border = (130, 168, 112)
        label = tr("farmer_turn")
    else:
        bg = (126, 74, 74)
        border = (178, 110, 110)
        label = tr("mole_turn")
    pg.draw.rect(surf, bg, rect, border_radius=8)
    pg.draw.rect(surf, border, rect, width=2, border_radius=8)
    txt = font.render(label, True, COL_BTN_TXT)
    surf.blit(txt, (rect.centerx - txt.get_width()//2, rect.centery - txt.get_height()//2))
    return rect

def draw_top_bar(surf, layout, text, font):
    bar = pg.Rect(0, 0, layout["W"], layout["TOP_H"])
    pg.draw.rect(surf, COL_INFO, bar)
    pg.draw.line(surf, (70,70,78), (0, bar.bottom - 1), (layout["W"], bar.bottom - 1), 1)

    txt = font.render(text, True, COL_TEXT)
    surf.blit(txt, (MARGIN, (layout["TOP_H"] - txt.get_height()) // 2))

def help_lines(mode):
    lines = [
        tr("goal"),
        tr("fit_rule"),
        tr("select_card"),
        tr("rotate"),
        tr("place"),
        tr("buy_rule"),
    ]
    if mode == "solo":
        lines.append(tr("solo_goal"))
    else:
        lines.append(tr("duel_goal"))
        lines.append(tr("mole_specials"))
        lines.append(tr("enter_confirm"))
    lines.append(f"{tr('r_restart')} | {tr('m_menu')} | {tr('h_close_help')} | {tr('f11_fullscreen')} | {tr('language_hint')}")
    return lines

def help_box_rect(w, h, title, lines, font, small_font):
    max_w = max([font.size(title)[0]] + [small_font.size(line)[0] for line in lines])
    box_w = min(w - MARGIN * 2, max(520, max_w + 64))
    box_h = 118 + len(lines) * 28
    return pg.Rect((w - box_w)//2, (h - box_h)//2, box_w, box_h)

def help_close_rect(w, h, title, lines, font, small_font):
    box = help_box_rect(w, h, title, lines, font, small_font)
    return pg.Rect(box.centerx - 70, box.bottom - 48, 140, 36)

def draw_help_box(surf, w, h, title, lines, font, small_font):
    overlay = pg.Surface((w, h), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 120))
    surf.blit(overlay, (0, 0))

    box = help_box_rect(w, h, title, lines, font, small_font)
    pg.draw.rect(surf, COL_INFO, box, border_radius=10)
    pg.draw.rect(surf, (92,92,104), box, width=2, border_radius=10)

    title_surf = font.render(title, True, COL_TEXT)
    surf.blit(title_surf, (box.centerx - title_surf.get_width()//2, box.y + 22))

    y = box.y + 68
    for line in lines:
        txt = small_font.render(line, True, (226,226,232))
        surf.blit(txt, (box.x + 32, y))
        y += 28

    close = help_close_rect(w, h, title, lines, font, small_font)
    pg.draw.rect(surf, (74,86,116), close, border_radius=8)
    pg.draw.rect(surf, (100,108,138), close, width=2, border_radius=8)
    label = small_font.render(tr("close"), True, COL_BTN_TXT)
    surf.blit(label, (close.centerx - label.get_width()//2, close.centery - label.get_height()//2))

def settings_box_rect(w, h):
    return pg.Rect(w//2 - 250, h//2 - 130, 500, 260)

def language_button_rect(w, h, code):
    box = settings_box_rect(w, h)
    x = box.x + 54 if code == "pt" else box.x + 266
    return pg.Rect(x, box.y + 116, 180, 52)

def settings_close_rect(w, h):
    box = settings_box_rect(w, h)
    return pg.Rect(box.centerx - 70, box.bottom - 56, 140, 36)

def draw_settings_box(surf, w, h, font, small_font):
    overlay = pg.Surface((w, h), pg.SRCALPHA)
    overlay.fill((0, 0, 0, 120))
    surf.blit(overlay, (0, 0))

    box = settings_box_rect(w, h)
    pg.draw.rect(surf, COL_INFO, box, border_radius=10)
    pg.draw.rect(surf, (92,92,104), box, width=2, border_radius=10)

    title = font.render(tr("settings_title"), True, COL_TEXT)
    surf.blit(title, (box.centerx - title.get_width()//2, box.y + 22))

    label = small_font.render(f"{tr('language')}: {lang.upper()}", True, (226,226,232))
    surf.blit(label, (box.centerx - label.get_width()//2, box.y + 72))

    for code, key in (("pt", "portuguese"), ("en", "english")):
        rect = language_button_rect(w, h, code)
        selected = lang == code
        pg.draw.rect(surf, COL_BTN if selected else (74,86,116), rect, border_radius=8)
        pg.draw.rect(surf, (120,132,150), rect, width=2, border_radius=8)
        txt = small_font.render(tr(key), True, COL_BTN_TXT)
        surf.blit(txt, (rect.centerx - txt.get_width()//2, rect.centery - txt.get_height()//2))

    close = settings_close_rect(w, h)
    pg.draw.rect(surf, (74,86,116), close, border_radius=8)
    pg.draw.rect(surf, (100,108,138), close, width=2, border_radius=8)
    close_label = small_font.render(tr("close"), True, COL_BTN_TXT)
    surf.blit(close_label, (close.centerx - close_label.get_width()//2, close.centery - close_label.get_height()//2))

# ===================== REGRAS AUX =====================
def any_legal(board, card):
    if card.special: return False
    comp = board.main_component_cells()
    if not comp: return False
    border=set()
    for x,y in comp:
        for _,nx,ny in board.neigh(x,y):
            if board.inb(nx,ny) and (nx,ny) not in board.cells:
                border.add((nx,ny))
    for x,y in border:
        if board.can_place(x,y,card): return True
    return False

def hand_has_legal(board, hand):
    return any(any_legal(board, c) for c in hand if not c.special) if hand else False

def buy_until_legal(board, hand, deck, selected_idx, hand_cap, fill_or_replace=True, limit=None):
    steps = 0
    while not hand_has_legal(board, hand) and len(deck) > 0:
        if len(hand) < hand_cap and fill_or_replace:
            hand.append(deck.pop())
        else:
            hand[selected_idx] = deck.pop()
        steps += 1
        if limit is not None and steps >= limit:
            break
    return hand, deck, hand_has_legal(board, hand)

# ------- especiais helpers -------
def find_special_index(hand, sp_id):
    for i,c in enumerate(hand):
        if c.special and c.special["id"] == sp_id:
            return i
    return -1

def consume_special(hand, sp_id):
    i = find_special_index(hand, sp_id)
    if i >= 0:
        del hand[i]
        return True
    return False

def clamp_sel(sel, hand):
    if not hand:
        return None
    if sel is None:
        return 0
    return max(0, min(sel, len(hand) - 1))

def side_from_mouse_in_cell(mx, my, gx, gy, TILE, board_x, board_y):
    px, py = grid_px(gx, gy, TILE, board_x, board_y)
    cx, cy = px + TILE//2, py + TILE//2
    dx, dy = mx - cx, my - cy
    if abs(dx) > abs(dy):
        return "E" if dx > 0 else "W"
    else:
        return "S" if dy > 0 else "N"

def apply_parede_falsa(board, gx, gy, side):
    # só no corpo principal, lado sem túnel e vizinho vazio
    if (gx,gy) not in board.cells: return False
    main = board.main_component_cells()
    if (gx,gy) not in main: return False
    c = board.cells[(gx,gy)]
    if side in c.ports: return False
    dx,dy = VEC[side]
    nx,ny = gx+dx, gy+dy
    if not board.inb(nx,ny): return False
    if (nx,ny) in board.cells: return False  # não quebrar adjacência existente
    # adicionar um "dead-end" na base antes de rotação, para que após rot vire 'side'
    inv = (4 - c.rot) % 4
    base_side = rot_dir(side, inv)
    new_pairs = list(c.base_pairs)
    new_pairs.append((base_side, base_side))
    c.base_pairs = tuple(new_pairs)
    board._update_open_after(gx, gy)
    return True

# ===================== MODO SOLO =====================
def run_solo():
    fullscreen=False
    layout = calc_layout()
    TILE=layout["TILE"]; W=layout["W"]; H=layout["H"]; BOARD_X=layout["BOARD_X"]; BOARD_Y=layout["BOARD_Y"]

    screen = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pg.display.set_caption(f"{tr('game_title')} — {tr('solo')}")
    clock=pg.time.Clock()
    font=pg.font.SysFont(None,26); small=pg.font.SysFont(None,23); big=pg.font.SysFont(None,34)
    show_help = False
    show_settings = False

    def nova_partida():
        board=Board(GRID_W,GRID_H)
        start = Card([("N","E"),("E","S"),("S","W"),("W","N")],0,"START")
        sx,sy=board.start; board.cells[(sx,sy)] = start; board._update_open_after(sx,sy)

        deck=make_deck(); random.shuffle(deck)
        hand=[]
        while len(hand)<HAND_FAZENDEIRO and deck: hand.append(deck.pop())
        sel = 0 if hand else None
        return board, deck, hand, sel, None, False

    board, deck, hand, sel, force_game_over, ended = nova_partida()

    running=True
    result="quit"
    while running:
        dt=clock.tick(FPS)
        for e in pg.event.get():
            if e.type==pg.QUIT: running=False
            elif e.type==pg.KEYDOWN:
                if e.key==pg.K_F11:
                    fullscreen=not fullscreen
                    layout = calc_layout()
                    TILE=layout["TILE"]; W=layout["W"]; H=layout["H"]; BOARD_X=layout["BOARD_X"]; BOARD_Y=layout["BOARD_Y"]
                    screen = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pg.FULLSCREEN if fullscreen else 0)
                elif e.key==pg.K_r:
                    board, deck, hand, sel, force_game_over, ended = nova_partida()
                elif e.key==pg.K_m:
                    result="menu"; running=False
                elif e.key==pg.K_h:
                    show_help = not show_help
                elif e.key==pg.K_l:
                    toggle_lang()
                    pg.display.set_caption(f"{tr('game_title')} — {tr('solo')}")
                elif ended:
                    continue
                elif e.unicode in "12345":
                    i=int(e.unicode)-1
                    if i < len(hand): sel = i
                elif e.key==pg.K_SPACE:
                    if not hand_has_legal(board, hand):
                        hand, deck, ok = buy_until_legal(board, hand, deck, sel, HAND_FAZENDEIRO, True, None)
                        if not ok and len(deck) == 0:
                            force_game_over = "no_play_after_buy"
            elif e.type==pg.MOUSEBUTTONDOWN:
                mx,my=pg.mouse.get_pos()
                if show_settings:
                    if e.button==1:
                        if language_button_rect(W, H, "pt").collidepoint(mx,my):
                            set_lang("pt")
                            pg.display.set_caption(f"{tr('game_title')} — {tr('solo')}")
                        elif language_button_rect(W, H, "en").collidepoint(mx,my):
                            set_lang("en")
                            pg.display.set_caption(f"{tr('game_title')} — {tr('solo')}")
                        elif settings_close_rect(W, H).collidepoint(mx,my):
                            show_settings = False
                    continue
                if show_help:
                    title = f"{tr('how_to_play')} — {tr('solo')}"
                    lines = help_lines("solo")
                    if e.button==1 and help_close_rect(W, H, title, lines, font, small).collidepoint(mx,my):
                        show_help = False
                    continue
                if e.button==1 and menu_button_rect(layout).collidepoint(mx,my):
                    result="menu"; running=False
                    continue
                if e.button==1 and settings_button_rect(layout).collidepoint(mx,my):
                    show_settings = True
                    continue
                if ended:
                    continue
                if e.button==3 and sel is not None and not hand[sel].special:
                    hand[sel] = hand[sel].rotated()
                if e.button==1:
                    if buy_button_rect(layout).collidepoint(mx,my) and not hand_has_legal(board, hand) and len(deck)>0:
                        hand, deck, ok = buy_until_legal(board, hand, deck, sel, HAND_FAZENDEIRO, True, None)
                        if not ok and len(deck) == 0:
                            force_game_over = "no_play_after_buy"
                    for i,r in enumerate(hand_rects(layout,TILE,HAND_FAZENDEIRO)):
                        if i<len(hand) and r.collidepoint(mx,my): sel=i
            elif e.type==pg.MOUSEBUTTONUP and e.button==1 and sel is not None:
                if ended:
                    continue
                mx,my=pg.mouse.get_pos()
                gx=(mx-BOARD_X)//TILE; gy=(my-BOARD_Y)//TILE
                if board.inb(gx,gy) and not hand[sel].special and board.can_place(gx,gy,hand[sel]):
                    if board.place(gx,gy,hand[sel]):
                        if deck: hand[sel]=deck.pop()
                        else:
                            hand.pop(sel); sel = clamp_sel(sel, hand)

        # estados
        win  = board.all_closed()
        trav = not hand_has_legal(board, hand)
        lose = False; reason=""

        if force_game_over:
            lose=True; reason=tr(force_game_over)
        elif not win and trav and len(deck)==0:
            lose=True; reason=tr("empty_deck")
        ended = win or lose

        # draw
        screen.fill(COL_BG); draw_grid(screen, TILE, BOARD_X, BOARD_Y)
        for (x,y),c in board.cells.items():
            px,py=grid_px(x,y,TILE,BOARD_X,BOARD_Y); draw_card(screen,px,py,c,TILE)

        # preview
        if sel is not None and sel < len(hand):
            mx,my=pg.mouse.get_pos()
            gx=(mx-BOARD_X)//TILE; gy=(my-BOARD_Y)//TILE
            ok = board.inb(gx,gy) and not hand[sel].special and board.can_place(gx,gy,hand[sel])
            px,py = grid_px(max(0,min(GRID_W-1,gx)), max(0,min(GRID_H-1,gy)), TILE, BOARD_X, BOARD_Y)
            draw_card(screen, px, py, hand[sel], TILE, ghost=True, ok=ok)

        pg.draw.rect(screen, COL_HAND, (0, layout["HAND_Y"], W, layout["HAND_H"]))
        buy_enabled = trav and len(deck)>0 and not ended
        for i,r in enumerate(hand_rects(layout,TILE,HAND_FAZENDEIRO)):
            if i < len(hand):
                draw_card(screen, r.x, r.y, hand[i], TILE, selected=(i==sel))
            else:
                pg.draw.rect(screen,(50,50,56),r,border_radius=10)
                pg.draw.rect(screen,COL_WALL,r,width=2,border_radius=10)
        draw_settings_button(screen, layout, font)
        draw_menu_button(screen, layout, font)
        draw_buy_button(screen, layout, font, buy_enabled)

        top_text = (
            f"{tr('solo')} | {tr('exits')}: {len(board.open)} | {tr('deck')}: {len(deck)} | "
            f"{tr('turns')}: {board.turns} | {tr('r_restart')} | {tr('m_menu')} | "
            f"{tr('h_help')} | {tr('f11_fullscreen')} | {tr('language_hint')}: {lang.upper()}"
        )
        draw_top_bar(screen, layout, top_text, font)

        if win:
            m=big.render(tr("victory"),True,COL_OK)
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+6))
        elif lose:
            m=big.render(f"{tr('game_over')}: {reason}",True,COL_BAD)
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+6))
        elif trav and len(deck)>0:
            m=font.render(tr("no_valid_play"),True,(240,220,120))
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+10))

        if show_help:
            draw_help_box(screen, W, H, f"{tr('how_to_play')} — {tr('solo')}", help_lines("solo"), font, small)
        if show_settings:
            draw_settings_box(screen, W, H, font, small)

        pg.display.flip()
    return result

# ===================== MODO DUELO 1x1 =====================
def run_duelo():
    fullscreen=False
    layout = calc_layout()
    TILE=layout["TILE"]; W=layout["W"]; H=layout["H"]; BOARD_X=layout["BOARD_X"]; BOARD_Y=layout["BOARD_Y"]

    screen = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pg.display.set_caption(f"{tr('game_title')} — {tr('duel')} 1×1")
    clock=pg.time.Clock()
    font=pg.font.SysFont(None,26); small=pg.font.SysFont(None,23); big=pg.font.SysFont(None,34)
    show_help = False
    show_settings = False

    def nova_partida():
        board=Board(GRID_W,GRID_H)
        start = Card([("N","E"),("E","S"),("S","W"),("W","N")],0,"START")
        sx,sy=board.start; board.cells[(sx,sy)] = start; board._update_open_after(sx,sy)

        # baralho compartilhado + especiais da toupeira
        deck=make_deck(); random.shuffle(deck)
        specials = make_mole_specials(n=2)

        hand_fazendeiro=[]
        while len(hand_fazendeiro)<HAND_FAZENDEIRO and deck: hand_fazendeiro.append(deck.pop())
        # toupeira: 3 normais + 2 especiais funcionais
        hand_toupeira=[]
        while len(hand_toupeira)<3 and deck: hand_toupeira.append(deck.pop())
        hand_toupeira.extend(specials[:max(0, HAND_TOUPEIRA-3)])

        sel = 0
        turn = "FAZENDEIRO"   # alterna FAZENDEIRO / TOUPEIRA
        mole_pos = board.start  # peão da toupeira (stub para futuras mecânicas)
        special_mode = None
        troca_selected = set()
        force_game_over=None
        ended=False
        return board, deck, hand_fazendeiro, hand_toupeira, sel, turn, mole_pos, special_mode, troca_selected, force_game_over, ended

    board, deck, hand_fazendeiro, hand_toupeira, sel, turn, mole_pos, special_mode, troca_selected, force_game_over, ended = nova_partida()

    def cur_hand():
        return hand_fazendeiro if turn=="FAZENDEIRO" else hand_toupeira

    def cur_hand_cap():
        return HAND_FAZENDEIRO if turn=="FAZENDEIRO" else HAND_TOUPEIRA

    def can_buy_now():
        h = cur_hand()
        return (not hand_has_legal(board, h)) and (len(deck)>0)

    running=True
    result="quit"
    while running:
        dt=clock.tick(FPS)
        hand = cur_hand()

        for e in pg.event.get():
            if e.type==pg.QUIT: running=False
            elif e.type==pg.KEYDOWN:
                if e.key==pg.K_F11:
                    fullscreen=not fullscreen
                    layout = calc_layout()
                    TILE=layout["TILE"]; W=layout["W"]; H=layout["H"]; BOARD_X=layout["BOARD_X"]; BOARD_Y=layout["BOARD_Y"]
                    screen = pg.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pg.FULLSCREEN if fullscreen else 0)

                # ===== jogo =====
                elif e.key==pg.K_r:
                    board, deck, hand_fazendeiro, hand_toupeira, sel, turn, mole_pos, special_mode, troca_selected, force_game_over, ended = nova_partida()
                    hand = cur_hand()
                elif e.key==pg.K_m:
                    result="menu"; running=False
                elif e.key==pg.K_h:
                    show_help = not show_help
                elif e.key==pg.K_l:
                    toggle_lang()
                    pg.display.set_caption(f"{tr('game_title')} — {tr('duel')} 1×1")
                elif ended:
                    continue
                elif e.unicode in "12345" and special_mode != "TROCA":
                    i=int(e.unicode)-1
                    if i < len(hand): sel = i
                elif e.key==pg.K_SPACE and special_mode is None:
                    # compra até achar jogada (hardcore por jogador)
                    if not hand_has_legal(board, hand):
                        hand, deck, ok = buy_until_legal(board, hand, deck, sel, cur_hand_cap(), True, None)
                        if turn=="FAZENDEIRO": hand_fazendeiro=hand
                        else: hand_toupeira=hand
                        if not ok and len(deck) == 0:
                            force_game_over = "no_play_after_buy"

                # ===== especiais da toupeira =====
                if turn=="TOUPEIRA":
                    # ativar Buraco escondido
                    if e.unicode in ("p","P") and special_mode is None and find_special_index(hand_toupeira,"PA")>=0:
                        special_mode = "PA"
                        troca_selected.clear()
                    # ativar TROCA
                    elif e.unicode in ("t","T") and special_mode is None and find_special_index(hand_toupeira,"TROCA")>=0:
                        special_mode = "TROCA"
                        troca_selected.clear()
                    # confirmar TROCA
                    elif e.key==pg.K_RETURN and special_mode=="TROCA":
                        if len(troca_selected)>0:
                            replaced=0
                            for idx in sorted(troca_selected):
                                if idx < len(hand_toupeira) and len(deck)>0 and not hand_toupeira[idx].special:
                                    hand_toupeira[idx] = deck.pop()
                                    replaced += 1
                            if replaced>0 and consume_special(hand_toupeira,"TROCA"):
                                sel = clamp_sel(sel, hand_toupeira)
                                # encerra turno
                                special_mode=None; troca_selected.clear()
                                turn="FAZENDEIRO"
                                sel = clamp_sel(sel, hand_fazendeiro)
                            else:
                                # nada trocado? sai do modo
                                special_mode=None; troca_selected.clear()

            elif e.type==pg.MOUSEBUTTONDOWN:
                mx,my=pg.mouse.get_pos()
                if show_settings:
                    if e.button==1:
                        if language_button_rect(W, H, "pt").collidepoint(mx,my):
                            set_lang("pt")
                            pg.display.set_caption(f"{tr('game_title')} — {tr('duel')} 1×1")
                        elif language_button_rect(W, H, "en").collidepoint(mx,my):
                            set_lang("en")
                            pg.display.set_caption(f"{tr('game_title')} — {tr('duel')} 1×1")
                        elif settings_close_rect(W, H).collidepoint(mx,my):
                            show_settings = False
                    continue
                if show_help:
                    title = f"{tr('how_to_play')} — {tr('duel')}"
                    lines = help_lines("duelo")
                    if e.button==1 and help_close_rect(W, H, title, lines, font, small).collidepoint(mx,my):
                        show_help = False
                    continue
                if e.button==1 and menu_button_rect(layout).collidepoint(mx,my):
                    result="menu"; running=False
                    continue
                if e.button==1 and settings_button_rect(layout).collidepoint(mx,my):
                    show_settings = True
                    continue
                if ended:
                    continue
                if e.button==3 and hand and sel is not None and not hand[sel].special and special_mode is None:
                    hand[sel]=hand[sel].rotated()
                if e.button==1:
                    if special_mode is None and buy_button_rect(layout).collidepoint(mx,my) and can_buy_now():
                        hand, deck, ok = buy_until_legal(board, hand, deck, sel, cur_hand_cap(), True, None)
                        if turn=="FAZENDEIRO": hand_fazendeiro=hand
                        else: hand_toupeira=hand
                        if not ok and len(deck)==0:
                            force_game_over = "no_play_after_buy"
                    # selecionar carta na mão
                    for i,r in enumerate(hand_rects(layout,TILE,cur_hand_cap())):
                        if i<len(hand) and r.collidepoint(mx,my):
                            if special_mode=="TROCA" and turn=="TOUPEIRA":
                                # alterna seleção (máx 2)
                                if i in troca_selected:
                                    troca_selected.remove(i)
                                else:
                                    if len(troca_selected) < 2:
                                        troca_selected.add(i)
                            else:
                                sel=i

            elif e.type==pg.MOUSEBUTTONUP and e.button==1:
                if ended:
                    continue
                mx,my=pg.mouse.get_pos()
                gx=(mx-BOARD_X)//TILE; gy=(my-BOARD_Y)//TILE

                # usar Buraco escondido com clique no tabuleiro
                if special_mode=="PA" and turn=="TOUPEIRA":
                    if board.inb(gx,gy):
                        side = side_from_mouse_in_cell(mx,my,gx,gy,TILE,BOARD_X,BOARD_Y)
                        if apply_parede_falsa(board, gx, gy, side):
                            if consume_special(hand_toupeira, "PA"):
                                sel = clamp_sel(sel, hand_toupeira)
                                special_mode=None
                                turn="FAZENDEIRO"    # consumir o turno
                                sel = clamp_sel(sel, hand_fazendeiro)
                        else:
                            # falhou: mantém no modo PA, usuário tenta de novo
                            pass
                    continue

                # jogada normal (se não estiver em modo especial)
                if special_mode is None and hand and sel is not None and board.inb(gx,gy):
                    if not hand[sel].special and board.can_place(gx,gy,hand[sel]):
                        if board.place(gx,gy,hand[sel]):
                            if deck: hand[sel]=deck.pop()
                            else:
                                hand.pop(sel); sel = clamp_sel(sel, hand)
                            # troca de turno
                            if turn=="FAZENDEIRO":
                                hand_fazendeiro=hand
                                turn="TOUPEIRA"
                                sel = clamp_sel(sel, hand_toupeira)
                            else:
                                hand_toupeira=hand
                                turn="FAZENDEIRO"
                                sel = clamp_sel(sel, hand_fazendeiro)

        # estados e vitórias
        win_fazendeiro = board.all_closed()
        mole_keeps_open = (len(deck)==0 and not win_fazendeiro and len(board.open)>0)

        lose = False; reason=""
        if force_game_over:
            reason=tr(force_game_over)
            lose=True
        elif win_fazendeiro:
            reason=tr("farmer_wins")
            lose=True
        elif mole_keeps_open:
            reason=tr("mole_wins")
            lose=True
        ended = lose

        # draw
        screen.fill(COL_BG); draw_grid(screen, TILE, BOARD_X, BOARD_Y)
        for (x,y),c in board.cells.items():
            px,py=grid_px(x,y,TILE,BOARD_X,BOARD_Y); draw_card(screen,px,py,c,TILE)
        # peão da toupeira (visual)
        bx,by = mole_pos
        bpx,bpy = grid_px(bx,by,TILE,BOARD_X,BOARD_Y)
        pg.draw.circle(screen, COL_MOLE, (bpx+TILE//2, bpy+TILE//2), max(10, TILE//6))

        # preview jogada normal
        if hand and sel is not None and sel < len(hand) and special_mode is None:
            mx,my=pg.mouse.get_pos()
            gx=(mx-BOARD_X)//TILE; gy=(my-BOARD_Y)//TILE
            ok = board.inb(gx,gy) and not hand[sel].special and board.can_place(gx,gy,hand[sel])
            px,py = grid_px(max(0,min(GRID_W-1,gx)), max(0,min(GRID_H-1,gy)), TILE, BOARD_X, BOARD_Y)
            draw_card(screen, px, py, hand[sel], TILE, ghost=True, ok=ok)

        # mão do jogador da vez
        cap = cur_hand_cap()
        pg.draw.rect(screen, COL_HAND, (0, layout["HAND_Y"], W, layout["HAND_H"]))
        buy_enabled = special_mode is None and can_buy_now() and not ended
        slots = hand_rects(layout,TILE,cap)
        for i,r in enumerate(slots):
            if i < len(hand):
                sp_sel = (special_mode=="TROCA" and turn=="TOUPEIRA" and i in troca_selected)
                draw_card(screen, r.x, r.y, hand[i], TILE, selected=(i==sel and special_mode!="TROCA"), sp_selected=sp_sel)
            else:
                pg.draw.rect(screen,(50,50,56),r,border_radius=10)
                pg.draw.rect(screen,COL_WALL,r,width=2,border_radius=10)
        draw_turn_indicator(screen, layout, font, turn)
        draw_settings_button(screen, layout, font)
        draw_menu_button(screen, layout, font)
        draw_buy_button(screen, layout, font, buy_enabled)

        top_text = (
            f"{tr('duel')} | {tr('turn')}: {turn_label(turn)} | {tr('exits')}: {len(board.open)} | "
            f"{tr('deck')}: {len(deck)} | {tr('turns')}: {board.turns} | {tr('r_restart')} | "
            f"{tr('m_menu')} | {tr('h_help')} | {tr('f11_fullscreen')} | {tr('language_hint')}: {lang.upper()}"
        )
        draw_top_bar(screen, layout, top_text, font)

        if lose:
            m=big.render(reason,True,COL_BAD)
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+6))
        elif special_mode=="PA":
            m=font.render(tr("hidden_hole"),True,(240,220,120))
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+10))
        elif special_mode=="TROCA":
            m=font.render(tr("quick_dig"),True,(240,220,120))
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+10))
        elif special_mode is None and can_buy_now():
            m=font.render(tr("no_valid_play"),True,(240,220,120))
            screen.blit(m,(W//2-m.get_width()//2, layout["HAND_Y"]+10))

        if show_help:
            draw_help_box(screen, W, H, f"{tr('how_to_play')} — {tr('duel')}", help_lines("duelo"), font, small)
        if show_settings:
            draw_settings_box(screen, W, H, font, small)

        pg.display.flip()
    return result

# ===================== MENU SIMPLES =====================
def main():
    modo_cli = None
    if "--modo" in sys.argv:
        i=sys.argv.index("--modo")
        if i+1 < len(sys.argv):
            modo_cli = sys.argv[i+1].strip().lower()

    pg.init()
    if modo_cli == "solo":
        if run_solo() != "menu":
            pg.quit()
            return
    elif modo_cli == "duelo":
        if run_duelo() != "menu":
            pg.quit()
            return
    elif modo_cli is not None:
        pg.quit()
        return

    # menu
    layout = calc_layout()
    W,H= max(640, layout["W"]//2), max(420, layout["H"]//2)
    screen = pg.display.set_mode((W,H))
    pg.display.set_caption(tr("choose_mode"))
    font=pg.font.SysFont(None,36); small=pg.font.SysFont(None,24)
    clock=pg.time.Clock()

    solo_btn = pg.Rect(W//2-140, H//2-60, 280, 56)
    duel_btn = pg.Rect(W//2-140, H//2+10, 280, 56)
    help_btn = pg.Rect(W//2-140, H//2+80, 132, 48)
    config_btn = pg.Rect(W//2+8, H//2+80, 132, 48)

    running=True
    show_help=False
    show_settings=False
    while running:
        clock.tick(60)
        for e in pg.event.get():
            if e.type==pg.QUIT: running=False
            elif e.type==pg.MOUSEBUTTONDOWN and e.button==1:
                mx,my = pg.mouse.get_pos()
                if show_settings:
                    if language_button_rect(W, H, "pt").collidepoint(mx,my):
                        set_lang("pt")
                        pg.display.set_caption(tr("choose_mode"))
                    elif language_button_rect(W, H, "en").collidepoint(mx,my):
                        set_lang("en")
                        pg.display.set_caption(tr("choose_mode"))
                    elif settings_close_rect(W, H).collidepoint(mx,my):
                        show_settings = False
                    continue
                if show_help:
                    title = tr("how_to_play")
                    lines = help_lines("duelo")
                    if help_close_rect(W, H, title, lines, font, small).collidepoint(mx,my):
                        show_help = False
                    continue
                if solo_btn.collidepoint(mx,my):
                    if run_solo() == "menu":
                        screen = pg.display.set_mode((W,H))
                        pg.display.set_caption(tr("choose_mode"))
                    else:
                        running=False
                elif duel_btn.collidepoint(mx,my):
                    if run_duelo() == "menu":
                        screen = pg.display.set_mode((W,H))
                        pg.display.set_caption(tr("choose_mode"))
                    else:
                        running=False
                elif help_btn.collidepoint(mx,my):
                    show_help = not show_help
                elif config_btn.collidepoint(mx,my):
                    show_settings = True
            elif e.type==pg.KEYDOWN:
                if e.key==pg.K_1:
                    if run_solo() == "menu":
                        screen = pg.display.set_mode((W,H))
                        pg.display.set_caption(tr("choose_mode"))
                    else:
                        running=False
                elif e.key==pg.K_2:
                    if run_duelo() == "menu":
                        screen = pg.display.set_mode((W,H))
                        pg.display.set_caption(tr("choose_mode"))
                    else:
                        running=False
                elif e.key==pg.K_h:
                    show_help = not show_help
                elif e.key==pg.K_l:
                    toggle_lang()
                    pg.display.set_caption(tr("choose_mode"))

        screen.fill((22,22,26))
        title = font.render(tr("choose_mode"), True, COL_TEXT)
        screen.blit(title, (W//2-title.get_width()//2, 40))
        pg.draw.rect(screen, (70,120,90), solo_btn, border_radius=10)
        pg.draw.rect(screen, (120,90,70), duel_btn, border_radius=10)
        pg.draw.rect(screen, (74,86,116), help_btn, border_radius=10)
        pg.draw.rect(screen, (86,82,118), config_btn, border_radius=10)
        solo_label = font.render(tr("level_solo"), True, (20,20,20))
        duel_label = font.render(tr("level_duel"), True, (20,20,20))
        help_label = small.render(tr("how_to_play"), True, COL_BTN_TXT)
        config_label = small.render(tr("settings"), True, COL_BTN_TXT)
        screen.blit(solo_label, (solo_btn.centerx-solo_label.get_width()//2, solo_btn.centery-solo_label.get_height()//2))
        screen.blit(duel_label, (duel_btn.centerx-duel_label.get_width()//2, duel_btn.centery-duel_label.get_height()//2))
        screen.blit(help_label, (help_btn.centerx-help_label.get_width()//2, help_btn.centery-help_label.get_height()//2))
        screen.blit(config_label, (config_btn.centerx-config_label.get_width()//2, config_btn.centery-config_label.get_height()//2))
        hint = small.render(f"{tr('shortcuts')}: [1] {tr('solo')} | [2] {tr('duel')} | [H] {tr('help')} | {tr('language_hint')}: {lang.upper()}", True, (210,210,215))
        screen.blit(hint, (W//2-hint.get_width()//2, H-40))
        if show_help:
            draw_help_box(screen, W, H, tr("how_to_play"), help_lines("duelo"), font, small)
        if show_settings:
            draw_settings_box(screen, W, H, font, small)
        pg.display.flip()

    pg.quit()

if __name__ == "__main__":
    main()
