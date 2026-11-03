#!/usr/bin/env python3
"""Art for v1.2: worlds 6-9 (Animal Friends, Things That Go, Opposites, Music Makers)
and counting to five. Renders only these files, so hand-replaced PNGs elsewhere survive.

Same style as make_art.py (flat shapes, walnut outlines); it reuses its helpers.
Run:  python3 scripts/make_art_v12.py
"""
import math
import sys

import make_art as A
from make_art import (AMBER, COLOURS, CREAM, S, S4, WALNUT, WOOD, WOOD_DARK, WOOD_LIGHT, card, crate, g,
                      save, star_path)

# --- animals (200 x 200) -----------------------------------------------------------

def cow():
    return f'''
<path d="M40,132 L40,176 M66,138 L66,180 M128,138 L128,180 M154,132 L154,176" {S} stroke-width="14"/>
<ellipse cx="98" cy="118" rx="70" ry="42" fill="#FFFDF7" {S}/>
<path d="M60,92 Q78,96 74,118 Q58,124 52,108 Z M110,128 Q130,118 140,138 Q122,152 108,142 Z" fill="{WALNUT}"/>
<path d="M28,112 Q14,124 18,146" fill="none" {S}/>
<ellipse cx="160" cy="88" rx="30" ry="32" fill="#FFFDF7" {S}/>
<path d="M140,62 Q132,46 142,40 M180,62 Q188,46 178,40" fill="none" {S}/>
<ellipse cx="166" cy="110" rx="22" ry="14" fill="#F4B6B6" {S4}/>
<circle cx="160" cy="110" r="3" fill="{WALNUT}"/><circle cx="172" cy="110" r="3" fill="{WALNUT}"/>
<circle cx="150" cy="82" r="5" fill="{WALNUT}"/><circle cx="172" cy="82" r="5" fill="{WALNUT}"/>'''


def cat():
    return f'''
<path d="M146,160 Q190,150 176,108 Q170,92 160,100 Q172,116 160,140" fill="#F4A340" {S}/>
<ellipse cx="100" cy="142" rx="54" ry="44" fill="#F4A340" {S}/>
<path d="M58,50 L70,92 L92,74 Z M142,50 L130,92 L108,74 Z" fill="#F4A340" {S}/>
<circle cx="100" cy="92" r="42" fill="#F4A340" {S}/>
<path d="M80,64 L84,74 M100,58 L100,70 M120,64 L116,74" stroke="#C97A22" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="84" cy="90" rx="6" ry="9" fill="{WALNUT}"/><ellipse cx="116" cy="90" rx="6" ry="9" fill="{WALNUT}"/>
<path d="M94,104 L106,104 L100,110 Z" fill="#E8789A" {S4}/>
<path d="M100,110 Q94,118 88,114 M100,110 Q106,118 112,114" fill="none" {S4}/>
<path d="M60,102 L80,106 M60,114 L80,110 M140,102 L120,106 M140,114 L120,110" stroke="{WALNUT}" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="80" cy="182" rx="16" ry="8" fill="#F4A340" {S4}/><ellipse cx="120" cy="182" rx="16" ry="8" fill="#F4A340" {S4}/>'''


def goat():
    return f'''
<path d="M50,134 L50,178 M74,138 L74,182 M124,138 L124,182 M146,134 L146,178" {S} stroke-width="12"/>
<ellipse cx="98" cy="118" rx="64" ry="38" fill="#D9CBB3" {S}/>
<path d="M36,104 Q22,96 28,86" fill="none" {S}/>
<path d="M140,66 Q150,34 176,40 Q160,48 158,70 Z" fill="#A08560" {S4}/>
<ellipse cx="150" cy="88" rx="26" ry="30" fill="#D9CBB3" {S}/>
<path d="M126,82 Q108,78 112,92 Q120,94 128,90" fill="#D9CBB3" {S4}/>
<path d="M146,116 Q150,140 158,118" fill="#FFFDF7" {S4}/>
<circle cx="156" cy="82" r="5" fill="{WALNUT}"/><ellipse cx="164" cy="102" rx="4" ry="3" fill="{WALNUT}"/>'''


def fish():
    return f'''
<path d="M150,100 L190,66 L184,100 L190,134 Z" fill="#F57C00" {S}/>
<ellipse cx="96" cy="100" rx="66" ry="46" fill="#FF9800" {S}/>
<path d="M90,58 Q110,30 130,60" fill="#F57C00" {S4}/>
<path d="M86,76 Q100,100 86,124 M110,72 Q124,100 110,128" fill="none" stroke="#F57C00" stroke-width="6" stroke-linecap="round"/>
<circle cx="54" cy="90" r="11" fill="#fff" {S4}/><circle cx="52" cy="90" r="5" fill="{WALNUT}"/>
<path d="M32,110 Q42,116 52,112" fill="none" {S4}/>
<circle cx="30" cy="48" r="8" fill="#BFE3F7" {S4}/><circle cx="44" cy="26" r="5" fill="#BFE3F7" {S4}/>'''


def crab():
    return f'''
<path d="M50,120 L18,140 M50,134 L22,160 M150,120 L182,140 M150,134 L178,160" {S} stroke-width="10"/>
<path d="M62,96 L44,62 M138,96 L156,62" {S} stroke-width="10"/>
<path d="M30,44 Q46,28 60,46 L48,60 L40,52 Z M170,44 Q154,28 140,46 L152,60 L160,52 Z" fill="#E53935" {S}/>
<ellipse cx="100" cy="122" rx="62" ry="40" fill="#E53935" {S}/>
<path d="M84,84 L84,68 M116,84 L116,68" {S}/>
<circle cx="84" cy="64" r="10" fill="#fff" {S4}/><circle cx="116" cy="64" r="10" fill="#fff" {S4}/>
<circle cx="84" cy="64" r="5" fill="{WALNUT}"/><circle cx="116" cy="64" r="5" fill="{WALNUT}"/>
<path d="M84,128 Q100,142 116,128" fill="none" {S4}/>'''


def octopus():
    legs = "".join(f'<path d="M{x},120 Q{x + d},160 {x + 2 * d},182" fill="none" stroke="{WALNUT}" stroke-width="20" stroke-linecap="round"/>'
                   f'<path d="M{x},120 Q{x + d},160 {x + 2 * d},182" fill="none" stroke="#8E44AD" stroke-width="12" stroke-linecap="round"/>'
                   for x, d in [(52, -12), (78, -6), (100, 0), (122, 6), (148, 12)])
    return f'''{legs}
<path d="M40,118 Q36,30 100,28 Q164,30 160,118 Q100,136 40,118 Z" fill="#8E44AD" {S}/>
<circle cx="80" cy="84" r="12" fill="#fff" {S4}/><circle cx="120" cy="84" r="12" fill="#fff" {S4}/>
<circle cx="82" cy="86" r="6" fill="{WALNUT}"/><circle cx="122" cy="86" r="6" fill="{WALNUT}"/>
<path d="M88,106 Q100,116 112,106" fill="none" {S4}/>
<ellipse cx="72" cy="52" rx="12" ry="7" fill="#fff" opacity="0.4" transform="rotate(-25 72 52)"/>'''


def bird():
    return f'''
<path d="M70,96 Q40,30 92,56 Z" fill="#1565C0" {S}/>
<ellipse cx="96" cy="114" rx="58" ry="38" fill="#42A5F5" {S}/>
<path d="M40,104 L12,86 L18,114 Z" fill="#1565C0" {S}/>
<path d="M104,98 Q150,24 150,96 Z" fill="#1E88E5" {S}/>
<circle cx="140" cy="100" r="24" fill="#42A5F5" {S}/>
<path d="M160,96 L186,104 L160,112 Z" fill="{AMBER}" {S4}/>
<circle cx="146" cy="94" r="5" fill="{WALNUT}"/>
<ellipse cx="96" cy="128" rx="30" ry="16" fill="#E3F2FD"/>'''


def butterfly():
    return f'''
<path d="M100,96 Q50,20 26,58 Q14,96 96,104 Z" fill="#EC407A" {S}/>
<path d="M100,96 Q150,20 174,58 Q186,96 104,104 Z" fill="#EC407A" {S}/>
<path d="M98,108 Q44,112 46,156 Q66,174 98,118 Z" fill="#FFB300" {S}/>
<path d="M102,108 Q156,112 154,156 Q134,174 102,118 Z" fill="#FFB300" {S}/>
<circle cx="58" cy="66" r="10" fill="#FFF59D"/><circle cx="142" cy="66" r="10" fill="#FFF59D"/>
<rect x="92" y="70" width="16" height="88" rx="8" fill="{WALNUT}"/>
<path d="M96,72 Q84,48 74,44 M104,72 Q116,48 126,44" fill="none" {S4}/>'''


def bee():
    return f'''
<ellipse cx="78" cy="66" rx="28" ry="38" fill="#E3F2FD" opacity="0.9" transform="rotate(-25 78 66)" {S4}/>
<ellipse cx="118" cy="62" rx="28" ry="38" fill="#E3F2FD" opacity="0.9" transform="rotate(25 118 62)" {S4}/>
<ellipse cx="100" cy="118" rx="62" ry="44" fill="#FFC107" {S}/>
<path d="M78,78 Q70,118 78,158 M104,74 Q96,118 104,162 M130,80 Q122,118 130,156" fill="none" stroke="{WALNUT}" stroke-width="12" stroke-linecap="round"/>
<path d="M162,118 L184,124 L162,130 Z" fill="{WALNUT}"/>
<circle cx="52" cy="112" r="22" fill="#FFC107" {S}/>
<circle cx="46" cy="106" r="5" fill="{WALNUT}"/>
<path d="M40,96 Q30,74 22,70 M50,92 Q50,72 44,64" fill="none" {S4}/>'''


# --- vehicles ------------------------------------------------------------------------

def wheel(cx, cy, r=20):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WALNUT}"/><circle cx="{cx}" cy="{cy}" r="{r * 0.42:.0f}" fill="#C9C0B6"/>'


def bus():
    win = "".join(f'<rect x="{x}" y="64" width="26" height="26" rx="5" fill="#DDF1FF" {S4}/>' for x in (34, 70, 106))
    return f'''
<rect x="16" y="50" width="170" height="92" rx="16" fill="#FFB300" {S}/>
{win}<rect x="144" y="64" width="30" height="52" rx="5" fill="#DDF1FF" {S4}/>
<rect x="16" y="104" width="128" height="10" fill="#E08E00"/>
<circle cx="178" cy="126" r="6" fill="#FFF59D" {S4}/>
{wheel(52, 144)}{wheel(146, 144)}'''


def bicycle():
    return f'''
<circle cx="52" cy="128" r="36" fill="none" stroke="{WALNUT}" stroke-width="10"/>
<circle cx="150" cy="128" r="36" fill="none" stroke="{WALNUT}" stroke-width="10"/>
<path d="M52,128 L88,74 L132,74 L150,128 M88,74 L104,128 L132,74 M52,128 L104,128" fill="none" stroke="#E53935" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M80,62 L100,62" {S} stroke-width="10"/><path d="M132,74 L126,52 L144,48" fill="none" {S} stroke-width="8"/>
<circle cx="104" cy="128" r="8" fill="{WALNUT}"/>'''


def truck():
    return f'''
<rect x="14" y="54" width="110" height="80" rx="8" fill="#43A047" {S}/>
<path d="M124,80 L162,80 L188,108 L188,134 L124,134 Z" fill="#66BB6A" {S}/>
<path d="M134,88 L158,88 L176,108 L134,108 Z" fill="#DDF1FF" {S4}/>
<rect x="28" y="70" width="80" height="12" rx="6" fill="#81C784"/>
<circle cx="184" cy="122" r="5" fill="#FFF59D" {S4}/>
{wheel(48, 138)}{wheel(156, 138)}'''


def ship():
    return f'''
<rect x="88" y="34" width="24" height="44" rx="4" fill="#E53935" {S}/>
<rect x="88" y="34" width="24" height="10" fill="{WALNUT}"/>
<path d="M58,78 L150,78 L150,110 L58,110 Z" fill="#FFFDF7" {S}/>
<circle cx="80" cy="94" r="7" fill="#9ED3F5" {S4}/><circle cx="104" cy="94" r="7" fill="#9ED3F5" {S4}/><circle cx="128" cy="94" r="7" fill="#9ED3F5" {S4}/>
<path d="M14,110 L186,110 L164,162 L36,162 Z" fill="#1E5AA8" {S}/>
<path d="M14,174 Q40,160 66,174 Q92,188 118,174 Q144,160 170,174" fill="none" stroke="#64B5F6" stroke-width="7" stroke-linecap="round"/>'''


def submarine():
    return f'''
<path d="M96,56 L96,34 L124,34" fill="none" {S} stroke-width="8"/>
<rect x="80" y="54" width="44" height="30" rx="10" fill="#FFC107" {S}/>
<ellipse cx="100" cy="112" rx="84" ry="40" fill="#FFC107" {S}/>
<path d="M14,96 L4,84 L4,140 L14,128 Z" fill="#FFA000" {S4}/>
<circle cx="70" cy="110" r="13" fill="#9ED3F5" {S}/><circle cx="106" cy="110" r="13" fill="#9ED3F5" {S}/><circle cx="142" cy="110" r="13" fill="#9ED3F5" {S}/>
<circle cx="176" cy="60" r="7" fill="#BFE3F7" {S4}/><circle cx="188" cy="38" r="5" fill="#BFE3F7" {S4}/>'''


def plane():
    return f'''
<path d="M88,94 L60,40 L84,40 L124,94 Z" fill="#1E88E5" {S}/>
<path d="M16,96 L26,62 L40,62 L50,92 Z" fill="#1E88E5" {S}/>
<path d="M20,92 Q24,80 50,82 L160,82 Q194,86 194,104 Q190,118 160,118 L40,118 Q20,114 20,92 Z" fill="#FFFDF7" {S}/>
<circle cx="168" cy="100" r="9" fill="#9ED3F5" {S4}/>
''' + "".join(f'<circle cx="{x}" cy="100" r="6" fill="#9ED3F5" {S4}/>' for x in (70, 92, 114, 136)) + f'''
<path d="M88,108 L60,164 L84,164 L124,108 Z" fill="#1565C0" {S}/>'''


def helicopter():
    return f'''
<path d="M30,40 L170,40" {S} stroke-width="10"/><path d="M100,40 L100,62" {S} stroke-width="8"/>
<path d="M120,104 L184,96" {S} stroke-width="12"/><path d="M178,80 L190,112" {S} stroke-width="8"/>
<ellipse cx="96" cy="104" rx="56" ry="42" fill="#E53935" {S}/>
<path d="M66,98 Q70,72 100,70 L100,104 L66,104 Z" fill="#DDF1FF" {S4}/>
<path d="M60,146 L60,166 M120,146 L120,166 M40,168 L148,168" fill="none" {S} stroke-width="8"/>'''


def balloon():
    return f'''
<path d="M100,20 Q168,20 166,84 Q162,124 116,146 L84,146 Q38,124 34,84 Q32,20 100,20 Z" fill="#E53935" {S}/>
<path d="M100,20 Q70,60 84,146 M100,20 Q130,60 116,146" fill="none" stroke="#FFC107" stroke-width="10"/>
<path d="M100,20 Q70,60 84,146 M100,20 Q130,60 116,146" fill="none" stroke="{WALNUT}" stroke-width="3" opacity="0.4"/>
<path d="M84,146 L86,160 M116,146 L114,160" {S4}/>
<rect x="80" y="158" width="40" height="28" rx="5" fill="{WOOD}" {S}/>
<path d="M82,170 L118,170" stroke="{WOOD_DARK}" stroke-width="4"/>'''


# --- opposites -------------------------------------------------------------------------

def steam(x, y):
    return "".join(f'<path d="M{x + dx},{y} Q{x + dx - 10},{y - 16} {x + dx},{y - 30} Q{x + dx + 10},{y - 44} {x + dx},{y - 58}" '
                   f'fill="none" stroke="#B0BEC5" stroke-width="7" stroke-linecap="round"/>' for dx in (-20, 0, 20))


def teacup():
    return f'''{steam(92, 80)}
<path d="M146,112 Q182,112 178,138 Q172,156 140,150" fill="none" {S} stroke-width="10"/>
<path d="M34,96 L150,96 Q150,164 92,166 Q34,164 34,96 Z" fill="#E53935" {S}/>
<path d="M34,96 L150,96" {S}/>
<ellipse cx="92" cy="178" rx="72" ry="12" fill="#FFFDF7" {S}/>
<path d="M56,120 Q70,134 64,150" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'''


def soup():
    return f'''{steam(100, 82)}
<ellipse cx="100" cy="100" rx="80" ry="20" fill="#FB8C00" {S}/>
<path d="M20,100 Q24,172 100,172 Q176,172 180,100" fill="#FFFDF7" {S}/>
<circle cx="80" cy="98" r="7" fill="#43A047"/><circle cx="114" cy="102" r="6" fill="#E53935"/><circle cx="130" cy="96" r="5" fill="#43A047"/>
<path d="M150,90 L182,40" {S} stroke-width="10"/>'''


def campfire():
    return f'''
<path d="M100,30 Q150,84 132,128 Q120,150 100,150 Q80,150 68,128 Q50,84 100,30 Z" fill="#FF7043" {S}/>
<path d="M100,72 Q124,104 114,132 Q100,148 86,132 Q76,104 100,72 Z" fill="#FFCA28"/>
<path d="M36,170 L164,140 M36,140 L164,170" stroke="{WALNUT}" stroke-width="26" stroke-linecap="round"/>
<path d="M36,170 L164,140 M36,140 L164,170" stroke="{WOOD}" stroke-width="16" stroke-linecap="round"/>'''


def icecream():
    return f'''
<path d="M62,98 L100,186 L138,98 Z" fill="{WOOD_LIGHT}" {S}/>
<path d="M74,124 L126,124 M82,146 L118,146" stroke="{WOOD}" stroke-width="5"/>
<circle cx="80" cy="84" r="30" fill="#F8BBD0" {S}/>
<circle cx="120" cy="84" r="30" fill="#FFFDF7" {S}/>
<circle cx="100" cy="52" r="30" fill="#A1887F" {S}/>
<path d="M60,96 Q72,108 84,98 Q96,110 108,98 Q122,110 140,96" fill="none" {S4}/>
<circle cx="100" cy="22" r="8" fill="#E53935" {S4}/>'''


def snowman():
    return f'''
<circle cx="100" cy="140" r="48" fill="#FFFFFF" {S}/>
<circle cx="100" cy="72" r="34" fill="#FFFFFF" {S}/>
<path d="M66,22 L134,22 L130,42 L70,42 Z" fill="{WALNUT}"/><rect x="58" y="40" width="84" height="8" rx="4" fill="{WALNUT}"/>
<circle cx="88" cy="66" r="4" fill="{WALNUT}"/><circle cx="112" cy="66" r="4" fill="{WALNUT}"/>
<path d="M100,76 L124,82 L100,86 Z" fill="#FB8C00" {S4}/>
<path d="M70,98 Q100,112 130,98 L136,112 Q100,124 64,112 Z" fill="#E53935" {S4}/>
<circle cx="100" cy="132" r="5" fill="{WALNUT}"/><circle cx="100" cy="152" r="5" fill="{WALNUT}"/>
<path d="M54,124 L20,100 M146,124 L180,100" {S} stroke-width="7"/>'''


def icecubes():
    def cube(x, y, s):
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M10,40 L44,20 L90,32 L56,52 Z" fill="#E1F5FE" {S}/>'
                f'<path d="M10,40 L56,52 L56,100 L10,88 Z" fill="#B3E5FC" {S}/><path d="M56,52 L90,32 L90,80 L56,100 Z" fill="#81D4FA" {S}/>'
                f'<path d="M20,56 L32,60" stroke="#fff" stroke-width="6" stroke-linecap="round"/></g>')
    return cube(10, 60, 1.0) + cube(90, 70, 0.95) + cube(54, 6, 0.85)


def sun():
    rays = "".join(f'<path d="M100,100 L{100 + 86 * math.cos(a):.0f},{100 + 86 * math.sin(a):.0f}" '
                   f'stroke="#FFA000" stroke-width="12" stroke-linecap="round"/>' for a in [i * 3.14159 / 4 for i in range(8)])
    return f'''{rays}
<circle cx="100" cy="100" r="52" fill="#FFC107" {S}/>
<circle cx="82" cy="92" r="6" fill="{WALNUT}"/><circle cx="118" cy="92" r="6" fill="{WALNUT}"/>
<path d="M80,114 Q100,132 120,114" fill="none" {S}/>
<ellipse cx="70" cy="110" rx="9" ry="6" fill="#F48FB1" opacity="0.8"/><ellipse cx="130" cy="110" rx="9" ry="6" fill="#F48FB1" opacity="0.8"/>'''


def kite():
    return f'''
<path d="M120,128 Q100,160 120,176 Q140,190 118,198" fill="none" {S}/>
<path d="M112,160 L128,152 M116,182 L132,176" stroke="#E53935" stroke-width="8" stroke-linecap="round"/>
<path d="M120,14 L176,72 L120,128 L64,72 Z" fill="#E53935" {S}/>
<path d="M120,14 L120,128 M64,72 L176,72" {S4}/>
<path d="M120,14 L176,72 L120,72 Z M64,72 L120,128 L120,72 Z" fill="#FFC107"/>
<path d="M120,14 L176,72 L120,128 L64,72 Z" fill="none" {S}/>
<path d="M28,190 Q60,170 100,150" fill="none" stroke="{WALNUT}" stroke-width="3" stroke-dasharray="6 6"/>'''


def rainbow():
    cols = ["#E53935", "#FB8C00", "#FFC107", "#43A047", "#1E88E5", "#8E24AA"]
    arcs = "".join(f'<path d="M{20 + i * 12},150 A{80 - i * 12},{80 - i * 12} 0 0 1 {180 - i * 12},150" fill="none" '
                   f'stroke="{c}" stroke-width="13"/>' for i, c in enumerate(cols))
    return f'''{arcs}
<path d="M14,150 A86,86 0 0 1 186,150" fill="none" {S4}/>
<ellipse cx="34" cy="154" rx="30" ry="18" fill="#FFFFFF" {S}/><ellipse cx="166" cy="154" rx="30" ry="18" fill="#FFFFFF" {S}/>'''


def moon():
    return f'''
<path d="M120,22 Q44,30 46,104 Q50,178 128,180 Q72,150 74,100 Q76,48 120,22 Z" fill="#FFE082" {S}/>
<circle cx="80" cy="96" r="5" fill="{WALNUT}"/>
<path d="M70,118 Q80,128 90,120" fill="none" {S4}/>
<path d="{star_path(150, 70, 16, 7)}" fill="#FFE082" {S4}/><path d="{star_path(160, 128, 10, 4.5)}" fill="#FFE082" {S4}/>'''


def stars():
    return "".join(f'<path d="{star_path(x, y, r, r * 0.45)}" fill="#FFD54F" {S}/>' for x, y, r in
                   [(70, 70, 40), (140, 110, 32), (70, 150, 24), (150, 40, 18)])


def owl():
    return f'''
<path d="M50,66 L64,40 L82,58 Z M150,66 L136,40 L118,58 Z" fill="#8D6E63" {S}/>
<ellipse cx="100" cy="112" rx="60" ry="70" fill="#8D6E63" {S}/>
<ellipse cx="100" cy="134" rx="36" ry="40" fill="#D7CCC8"/>
<path d="M82,124 Q88,130 94,124 M106,124 Q112,130 118,124 M88,144 Q94,150 100,144 M100,144 Q106,150 112,144" fill="none" stroke="#A1887F" stroke-width="4" stroke-linecap="round"/>
<circle cx="76" cy="88" r="20" fill="#FFF8E1" {S4}/><circle cx="124" cy="88" r="20" fill="#FFF8E1" {S4}/>
<circle cx="76" cy="88" r="9" fill="{WALNUT}"/><circle cx="124" cy="88" r="9" fill="{WALNUT}"/>
<path d="M92,104 L108,104 L100,118 Z" fill="{AMBER}" {S4}/>
<path d="M70,178 L64,190 M80,180 L80,192 M120,180 L120,192 M130,178 L136,190" stroke="{AMBER}" stroke-width="6" stroke-linecap="round"/>'''


# --- music makers ----------------------------------------------------------------------

def tabla():
    return f'''
<path d="M24,78 L36,170 L94,170 L106,78 Z" fill="#8D5A3B" {S}/>
<ellipse cx="65" cy="78" rx="41" ry="14" fill="#FFFDF7" {S}/><circle cx="65" cy="78" r="9" fill="{WALNUT}"/>
<path d="M114,92 Q108,170 146,172 Q184,170 178,92 Z" fill="#B0BEC5" {S}/>
<ellipse cx="146" cy="92" rx="32" ry="12" fill="#FFFDF7" {S}/><circle cx="146" cy="92" r="8" fill="{WALNUT}"/>
<path d="M40,96 L46,160 M65,92 L65,164 M90,96 L84,160" stroke="#FFFDF7" stroke-width="3" opacity="0.6"/>'''


def xylophone():
    cols = ["#E53935", "#FB8C00", "#FFC107", "#43A047", "#1E88E5", "#8E24AA"]
    bars = "".join(f'<rect x="{22 + i * 27}" y="{58 + i * 5}" width="22" height="{96 - i * 10}" rx="6" fill="{c}" {S4}/>'
                   for i, c in enumerate(cols))
    return f'''
<path d="M14,76 L188,104 M14,150 L188,140" {S} stroke-width="8"/>
{bars}
<path d="M120,40 L176,14" {S} stroke-width="7"/><circle cx="116" cy="42" r="11" fill="#FFFDF7" {S4}/>'''


def flute():
    holes = "".join(f'<circle cx="{x}" cy="{100 - (x - 20) * 0.32:.1f}" r="5" fill="{WALNUT}"/>' for x in (64, 88, 112, 136, 160))
    return f'''
<path d="M14,118 L186,62" stroke="{WALNUT}" stroke-width="30" stroke-linecap="round"/>
<path d="M14,118 L186,62" stroke="{WOOD_LIGHT}" stroke-width="20" stroke-linecap="round"/>
<path d="M30,114 L36,112 M170,68 L176,66" stroke="#E53935" stroke-width="20"/>
<ellipse cx="42" cy="108" rx="6" ry="4" fill="{WALNUT}"/>{holes}
<path d="M26,150 Q40,140 54,150 M24,166 Q44,154 64,166" fill="none" stroke="#90CAF9" stroke-width="5" stroke-linecap="round"/>'''


def trumpet():
    return f'''
<path d="M18,100 L120,100" stroke="{WALNUT}" stroke-width="26" stroke-linecap="round"/>
<path d="M18,100 L120,100" stroke="#FFC107" stroke-width="16" stroke-linecap="round"/>
<path d="M118,100 L184,56 L184,144 Z" fill="#FFC107" {S}/>
<ellipse cx="184" cy="100" rx="10" ry="44" fill="#FFE082" {S}/>
<path d="M56,100 Q60,136 96,136 L120,136" fill="none" stroke="{WALNUT}" stroke-width="22" stroke-linecap="round"/>
<path d="M56,100 Q60,136 96,136 L120,136" fill="none" stroke="#FFC107" stroke-width="12" stroke-linecap="round"/>
<rect x="64" y="70" width="10" height="22" rx="4" fill="#FFE082" {S4}/><rect x="82" y="70" width="10" height="22" rx="4" fill="#FFE082" {S4}/><rect x="100" y="70" width="10" height="22" rx="4" fill="#FFE082" {S4}/>
<rect x="10" y="92" width="14" height="16" rx="4" fill="#FFE082" {S4}/>'''


def whistle():
    """Referee whistle: mouthpiece on the left, round chamber on the right, ring and cord."""
    return f'''
<path d="M120,96 Q150,62 176,74" fill="none" stroke="#E53935" stroke-width="6" stroke-linecap="round"/>
<circle cx="182" cy="76" r="9" fill="none" {S4}/>
<rect x="14" y="88" width="92" height="40" rx="12" fill="#B0BEC5" {S}/>
<rect x="14" y="88" width="30" height="40" rx="10" fill="#90A4AE" {S}/>
<circle cx="124" cy="120" r="44" fill="#CFD8DC" {S}/>
<circle cx="124" cy="120" r="16" fill="#90A4AE" {S4}/>
<rect x="84" y="88" width="22" height="12" fill="{WALNUT}"/>
<path d="M98,58 L108,40 M116,56 L124,34 M84,62 L88,44" stroke="#64B5F6" stroke-width="6" stroke-linecap="round"/>
<ellipse cx="108" cy="104" rx="10" ry="6" fill="#fff" opacity="0.7"/>'''


def maracas():
    def one(x, y, rot, col):
        return (f'<g transform="rotate({rot} {x} {y})"><rect x="{x - 8}" y="{y}" width="16" height="70" rx="8" fill="{WOOD}" {S4}/>'
                f'<ellipse cx="{x}" cy="{y - 34}" rx="32" ry="40" fill="{col}" {S}/>'
                f'<path d="M{x - 28},{y - 40} Q{x},{y - 22} {x + 28},{y - 40}" fill="none" stroke="#FFFDF7" stroke-width="6"/></g>')
    return (one(70, 120, -18, "#E53935") + one(132, 120, 18, "#FFC107")
            + f'<path d="M14,40 Q24,30 14,20 M186,40 Q176,30 186,20 M10,70 Q22,62 12,52" fill="none" stroke="{WALNUT}" stroke-width="5" stroke-linecap="round"/>')


def tambourine():
    jingles = "".join(f'<ellipse cx="{100 + 74 * math.cos(a):.0f}" cy="{100 + 74 * math.sin(a):.0f}" '
                      f'rx="12" ry="8" fill="#FFE082" {S4}/>' for a in [i * 3.14159 / 3 + 0.5 for i in range(6)])
    return f'''
<circle cx="100" cy="100" r="80" fill="{WOOD}" {S}/>
<circle cx="100" cy="100" r="62" fill="#FFF3E0" {S}/>
{jingles}
<path d="{star_path(100, 100, 26, 11)}" fill="#E53935" {S4}/>'''


def handbell():
    return f'''
<rect x="88" y="16" width="24" height="46" rx="10" fill="{WOOD}" {S}/>
<path d="M100,58 Q52,60 50,120 L40,150 L160,150 L150,120 Q148,60 100,58 Z" fill="#FFC107" {S}/>
<circle cx="100" cy="164" r="13" fill="#FFB300" {S}/>
<path d="M70,92 Q66,118 68,138" fill="none" stroke="#FFF59D" stroke-width="8" stroke-linecap="round"/>
<path d="M28,96 Q16,110 28,124 M172,96 Q184,110 172,124" fill="none" stroke="{WALNUT}" stroke-width="5" stroke-linecap="round"/>'''


# --- counting to five (cards reuse make_art's toys) ------------------------------------

COUNT_LAYOUT_MORE = {
    4: [(56, 56, 0.42), (144, 56, 0.42), (56, 144, 0.42), (144, 144, 0.42)],
    5: [(50, 50, 0.38), (150, 50, 0.38), (100, 100, 0.38), (50, 150, 0.38), (150, 150, 0.38)],
}


def dice(n, cx, cy, r):
    """Dice-style dots for counting bins (four and five)."""
    d = r * 0.42
    o = r * 0.75
    pts = {4: [(-o, -o), (o, -o), (-o, o), (o, o)], 5: [(-o, -o), (o, -o), (0, 0), (-o, o), (o, o)]}[n]
    return "".join(f'<circle cx="{cx + x:.1f}" cy="{cy + y:.1f}" r="{d:.1f}" fill="{WALNUT}"/>' for x, y in pts)


# --- bin plaques (drawn inside the 50-radius cream circle at 125,128) ------------------

def icon(body, s=0.38, dx=0, dy=0):
    """Place a 200x200 drawing in the bin's plaque."""
    return f'<g transform="translate({125 - 100 * s + dx:.1f} {128 - 100 * s + dy:.1f}) scale({s})">{body}</g>'


PLAQUES = {
    "land": (  # green hill with grass
        "#7CB342", f'<path d="M80,150 Q100,98 125,108 Q150,96 170,150 Z" fill="#7CB342" {S4}/>'
                   f'<path d="M96,150 L96,138 M110,150 L112,134 M140,150 L138,136 M154,150 L156,138" stroke="#33691E" stroke-width="4" stroke-linecap="round"/>'
                   f'<circle cx="150" cy="100" r="10" fill="#FFC107" {S4}/>'),
    "water": ("#1E88E5", "".join(f'<path d="M84,{y} Q95,{y - 10} 106,{y} Q117,{y + 10} 128,{y} Q139,{y - 10} 150,{y} Q161,{y + 10} 166,{y}" '
                                 f'fill="none" stroke="#1E88E5" stroke-width="7" stroke-linecap="round"/>' for y in (110, 128, 146))),
    "sky": ("#81D4FA", f'<path d="M86,138 Q80,116 102,114 Q108,96 128,100 Q146,92 154,112 Q172,114 166,138 Z" fill="#FFFFFF" {S4}/>'),
    "road": ("#90A4AE", f'<path d="M100,170 L116,86 L134,86 L150,170 Z" fill="#546E7A" {S4}/>'
                        f'<path d="M125,92 L125,104 M125,116 L125,130 M125,142 L125,160" stroke="#FFF59D" stroke-width="5" stroke-linecap="round"/>'),
    "sea": ("#1565C0", "".join(f'<path d="M84,{y} Q95,{y - 10} 106,{y} Q117,{y + 10} 128,{y} Q139,{y - 10} 150,{y} Q161,{y + 10} 166,{y}" '
                               f'fill="none" stroke="#1565C0" stroke-width="7" stroke-linecap="round"/>' for y in (110, 128, 146))),
    "air": ("#4FC3F7", f'<path d="M90,150 Q84,132 104,130 Q110,114 128,118 Q146,110 152,128 Q168,130 162,150 Z" fill="#FFFFFF" {S4}/>'
                       + icon(plane(), 0.3, dx=0, dy=-18)),
    "hot": ("#F4511E", f'<path d="M125,82 Q160,118 148,146 Q140,162 125,162 Q110,162 102,146 Q90,118 125,82 Z" fill="#FF7043" {S4}/>'
                       f'<path d="M125,112 Q140,132 134,148 Q125,158 116,148 Q110,132 125,112 Z" fill="#FFCA28"/>'),
    "cold": ("#4FC3F7", "".join(f'<path d="M125,128 L{125 + 36 * math.cos(a):.1f},{128 + 36 * math.sin(a):.1f}" '
                                f'stroke="#0288D1" stroke-width="7" stroke-linecap="round"/>' for a in [i * 3.14159 / 3 for i in range(6)])
                        + f'<circle cx="125" cy="128" r="7" fill="#0288D1"/>'),
    "day": ("#FFC107", icon(sun(), 0.42)),
    "night": ("#283593", f'<path d="M136,90 Q96,94 98,130 Q100,166 140,166 Q112,152 112,128 Q112,104 136,90 Z" fill="#FFE082" {S4}/>'
                         f'<path d="{star_path(148, 108, 10, 4.5)}" fill="#FFE082" {S4}/>'),
    "hit": (WOOD, f'<ellipse cx="125" cy="150" rx="34" ry="10" fill="#E53935" {S4}/>'
                  f'<path d="M100,92 L126,140" stroke="{WALNUT}" stroke-width="8" stroke-linecap="round"/><circle cx="98" cy="88" r="9" fill="#FFFDF7" {S4}/>'
                  f'<path d="M144,112 L156,100 M150,128 L166,124 M134,104 L136,88" stroke="#FB8C00" stroke-width="5" stroke-linecap="round"/>'),
    "blow": (WOOD, "".join(f'<path d="M{86 + o},{y} Q{120 + o},{y - 14} {150 + o},{y} Q{170 + o},{y + 10} {160 + o},{y + 20}" fill="none" '
                           f'stroke="#42A5F5" stroke-width="7" stroke-linecap="round"/>' for o, y in ((0, 104), (6, 126), (0, 148)))),
    "shake": (WOOD, f'<g transform="rotate(-20 125 128)"><rect x="119" y="128" width="12" height="40" rx="6" fill="{WOOD_DARK}" {S4}/>'
                    f'<ellipse cx="125" cy="110" rx="20" ry="25" fill="#E53935" {S4}/></g>'
                    f'<path d="M86,104 Q80,116 86,128 M164,104 Q170,116 164,128 M80,96 Q70,116 80,136 M170,96 Q180,116 170,136" fill="none" stroke="{WALNUT}" stroke-width="4" stroke-linecap="round"/>'),
}


ITEMS = {
    "cow": cow, "cat": cat, "goat": goat, "fish": fish, "crab": crab, "octopus": octopus,
    "bird": bird, "butterfly": butterfly, "bee": bee,
    "bus": bus, "bicycle": bicycle, "truck": truck, "ship": ship, "submarine": submarine,
    "plane": plane, "helicopter": helicopter, "balloon": balloon,
    "teacup": teacup, "soup": soup, "campfire": campfire, "icecream": icecream, "snowman": snowman,
    "icecubes": icecubes, "sun": sun, "kite": kite, "rainbow": rainbow, "moon": moon, "stars": stars, "owl": owl,
    "tabla": tabla, "xylophone": xylophone, "flute": flute, "trumpet": trumpet, "whistle": whistle,
    "maracas": maracas, "tambourine": tambourine, "handbell": handbell,
}


def make():
    for name, fn in ITEMS.items():
        save(f"items/{name}", fn(), 200, 200, 320)
    for toy in A.COUNT_TOYS:
        colour, fn = A.COUNT_TOYS[toy]
        for n, layout in COUNT_LAYOUT_MORE.items():
            parts = "".join(f'<g transform="translate({cx - 100 * s:.1f} {cy - 100 * s:.1f}) scale({s})">{fn(colour)}</g>'
                            for cx, cy, s in layout)
            save(f"items/count_{toy}_{n}", parts, 200, 200, 320)
    for n, word in ((4, "four"), (5, "five")):
        save(f"bins/bin_{word}", crate(WOOD, dice(n, 125, 128, 26)), 250, 200, 500)
    for bid, (panel, plaque) in PLAQUES.items():
        save(f"bins/bin_{bid}", crate(panel, plaque), 250, 200, 500)
    # World cards 6-9.
    save("worlds/world_6", card(g(cow(), 10, 92, 0.5) + g(fish(), 110, 104, 0.45) + g(bird(), 64, 16, 0.5), "#7CB342"), 300, 240, 450)
    save("worlds/world_7", card(g(bus(), 8, 116, 0.5) + g(A.boat(), 160, 108, 0.5) + g(plane(), 80, 14, 0.56), "#90A4AE"), 300, 240, 450)
    split = ('<defs><clipPath id="cardin"><rect x="12" y="12" width="276" height="216" rx="24"/></clipPath></defs>'
             '<g clip-path="url(#cardin)"><rect x="12" y="12" width="138" height="216" fill="#FFF3E0"/>'
             '<rect x="150" y="12" width="138" height="216" fill="#E3F2FD"/></g>')
    save("worlds/world_8", card(split + g(sun(), 24, 20, 0.5) + g(teacup(), 36, 120, 0.46)
                                + g(moon(), 176, 20, 0.5) + g(icecream(), 186, 118, 0.48), "#5C6BC0"), 300, 240, 450)
    save("worlds/world_9", card(g(A.toy_drum(), 12, 96, 0.5) + g(trumpet(), 96, 40, 0.56) + g(maracas(), 186, 104, 0.48),
                                "#8E24AA"), 300, 240, 450)


if __name__ == "__main__":
    make()
    A.render()
    print(f"rendered {len(A.JOBS)} images")
    sys.exit()
