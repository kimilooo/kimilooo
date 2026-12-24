"""Generate self-contained SVG project cards."""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "assets" / "studio"
icons = {
    "wallet": '''<rect x="23" y="32" width="75" height="51" rx="11" fill="#FFF7FC" stroke="#75578D" stroke-width="3"/><path d="M31 32v-9h54l9 9" fill="#D7C2F2" stroke="#75578D" stroke-width="3" stroke-linejoin="round"/><rect x="69" y="46" width="33" height="21" rx="8" fill="#DDB8E9" stroke="#75578D" stroke-width="2.6"/><circle cx="79" cy="56.5" r="3.6" fill="#75578D"/><path d="M36 74h22" stroke="#C39CD3" stroke-width="3" stroke-linecap="round"/>''',
    "server": '''<g stroke="#75578D" stroke-width="3" stroke-linejoin="round"><rect x="26" y="20" width="72" height="28" rx="8" fill="#FFF8FC"/><rect x="26" y="55" width="72" height="28" rx="8" fill="#FFF8FC"/><path d="M52 34h35M52 69h35" stroke="#BD9AD8" stroke-linecap="round"/><circle cx="39" cy="34" r="4" fill="#DCA8DA" stroke="none"/><circle cx="39" cy="69" r="4" fill="#A99AD8" stroke="none"/></g><path d="M20 8q3 8 11 11-8 3-11 11-3-8-11-11 8-3 11-11Z" fill="#CA90C7"/>''',
    "agent": '''<g stroke="#75578D" stroke-width="3" stroke-linejoin="round"><path d="M62 30V19" fill="none"/><circle cx="62" cy="16" r="5" fill="#E5B8E6"/><rect x="25" y="32" width="74" height="48" rx="17" fill="#FFF8FC"/><path d="M17 49h8v15h-8q-3 0-3-4v-7q0-4 3-4Zm82 0h8q3 0 3 4v7q0 4-3 4h-8Z" fill="#DFC8EE"/><path d="M45 56q3-6 7 0M73 56q3-6 7 0M57 66q5 5 10 0" fill="none" stroke-linecap="round"/><ellipse cx="37" cy="63" rx="5" ry="3" fill="#F2B3CD" stroke="none"/><ellipse cx="87" cy="63" rx="5" ry="3" fill="#F2B3CD" stroke="none"/></g>''',
    "shield": '''<path d="M62 17 96 30l-2 27q-4 19-32 31Q34 76 30 57L28 30Z" fill="#FFF8FC" stroke="#75578D" stroke-width="3" stroke-linejoin="round"/><path d="M62 34 80 42v15q-3 9-18 17-15-8-18-17V42Z" fill="#D8B6EB"/><path d="m52 54 7 7 13-15" fill="none" stroke="#75578D" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>''',
}
cards = [
    ("paybox", "PAYBOX LENS", "Local-first finance", "wallet", "#F4E9FF", "#EAD5FA"),
    ("electonet", "ELECTONET", "Server monitoring", "server", "#FCEAF3", "#F3D6E6"),
    ("envoy", "LEDGER ENVOY", "AI wallet agent", "agent", "#FCEAF3", "#F3D6E6"),
    ("firewall", "LEDGER FIREWALL", "Transaction inspection", "shield", "#F4E9FF", "#EAD5FA"),
]
for name, title, subtitle, icon, bg, blob in cards:
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 475 124" role="img" aria-labelledby="title">
<title id="title">{escape(title)} · {escape(subtitle)}</title>
<rect width="475" height="124" rx="18" fill="{bg}"/>
<rect x="1" y="1" width="473" height="122" rx="17" stroke="#CDB1DE" stroke-width="2" fill="none"/>
<circle cx="398" cy="62" r="47" fill="{blob}"/>
<g transform="translate(338 10) scale(.98)">{icons[icon]}</g>
<path d="M24 23q3 7 10 10-7 3-10 10-3-7-10-10 7-3 10-10Z" fill="#BA83C9"/>
<text x="40" y="36" font-family="Arial, Helvetica, sans-serif" font-size="11" letter-spacing="1.8" fill="#87659A" font-weight="700">PUBLIC PROJECT</text>
<text x="24" y="73" font-family="Arial, Helvetica, sans-serif" font-size="23" font-weight="700" fill="#503867">{escape(title)}</text>
<text x="24" y="97" font-family="Arial, Helvetica, sans-serif" font-size="15" fill="#76598E">{escape(subtitle)}</text>
</svg>
'''
    (ROOT/f"{name}.svg").write_text(svg, encoding="utf-8")
