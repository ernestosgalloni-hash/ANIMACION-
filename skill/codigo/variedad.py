"""Controla que un video no sea quieto, repetitivo ni recargado. No exige cantidades minimas: un minimo obliga a rellenar.  python3 variedad.py src/qf/<tema>.jsx   (nivelar.py mezclar lo corre solo)
Falla si: los personajes no actuan, sobran emociones, hay efectos puestos a mano, la musica cambia de mas o se repiten transiciones."""
import re, sys
from collections import Counter
from pathlib import Path
BASE = set('Banda Bg Figure Actor Camera Empuje Whip Fade Title Pop Sfx SndAt Voz Musica Ambiente Plano Corte Sombra Grid LowerThird InkText TypeText WordPop LetterPop Captions'.split())
TRANS = set('Empuje Whip Iris CardSlide Blinds DiagonalWipe ShapeReveal SpinIn LightLeak ColorBars SliceIn PanUp PaperTear Morph TileReveal InkSpread PageFlip ZoomFrom GlitchCut Shatter DoorsOpen SmokePuff Drip RippleReveal FocusIn PhotoDrop'.split())
NEUTRAS = ('calma', 'habla', 'escucha', 'mira')
def revisar(jsx):
    t = Path(jsx).read_text(encoding='utf-8'); t = re.sub(r'/\*.*?\*/', '', t, flags=re.S); t = re.sub(r'(?m)//.*$', '', t); mal = []
    lib = set(re.findall(r'(?m)^export const ([A-Z]\w+)', (Path(jsx).parent / 'lib.jsx').read_text(encoding='utf-8')))
    usos = Counter(c for c in re.findall(r'<([A-Z]\w+)', t) if c in lib); act, fig = usos['Actor'] + len(re.findall(r'\bemo:', t)), usos['Figure']
    emo = re.findall(r"\[\s*[^\[\],]+,\s*'(\w+)'", ' '.join(re.findall(r'emo(?:=\{|:\s*)(\[\[.*?\]\])', t, flags=re.S))); d = Counter(e for e in emo if e not in NEUTRAS)
    print(f'personajes: {act} Actor, {fig} Figure sueltas | emociones: {dict(d)}')
    if fig > act / 3 and fig > 1: mal.append(f'{fig} personajes son Figure quietas: pasarlos a <Actor emo=...> (Figure solo para multitudes de fondo; Actor sin emo ya esta vivo)')
    nt = [e for e in emo if e in NEUTRAS]
    if len(d) > 2 and not nt: mal.append('nadie descansa: todos los estados son emociones. Donde el guion no tiene una emocion, usar calma, habla, escucha o mira')
    seguidas = [l for l in re.findall(r'emo=?:?\s*\{?(\[\[.*?\]\])', t, flags=re.S) if len([e for e in re.findall(r"'(\w+)'", l) if e not in NEUTRAS]) > 3]
    if seguidas: mal.append(f'{len(seguidas)} personajes encadenan mas de 3 emociones en una escena: dejar solo las que cuentan algo')
    rp = [f'{k} x{v}' for k, v in d.items() if v > 3]
    if rp: mal.append('se repite la misma emocion: ' + ', '.join(rp))
    mus = re.findall(r"\[[^\[\],]+,\s*'(\w+)'", ' '.join(re.findall(r'<Banda[^>]*?tramos=\{(\[\[.*?\]\])', t, flags=re.S)))
    print('musica, en orden:', mus or 'sin <Banda>')
    if not mus: mal.append('falta la musica: <Banda tramos=...>')
    if len(mus) > 2: mal.append(f'{len(mus)} temas de musica: uno, o dos con un solo cambio en el giro de la historia')
    if len(d) and sum(d.values()) > max(2, esc_ := len(set(re.findall(r'<Esc\b[^>]*', t))) // 2): mal.append(f'{sum(d.values())} emociones: dejar solo las que dice el guion; el resto mira, escucha o habla')
    if re.search(r'<Sfx\b', t): mal.append('hay <Sfx> puestos a mano: van en <tema>_acciones.json, atados a la imagen y a la palabra')
    print('catalogo:', ', '.join(sorted(c for c in usos if c not in BASE | TRANS)))
    ts = re.findall(r"""['"](t_\w+)['"]""", t) + []; c = Counter(ts); seg = [a for a, b in zip(ts, ts[1:]) if a == b]
    print('sonidos de transicion, en orden:', ts)
    if re.search(r'`t_', t): mal.append('los sonidos de transicion se arman con una plantilla: escribir el nombre completo de cada uno')
    if seg or any(v > 1 for v in c.values()): mal.append('se repite el sonido de transicion: ' + ', '.join(sorted({*seg, *[k for k, v in c.items() if v > 1]})) + '. Uno distinto en cada corte')
    fam = [re.sub(r'\d+$', '', x) for x in ts]
    if len(fam) > 3 and len(set(fam)) < len(fam) * .6: mal.append('demasiados de la misma familia (barrido1, 2 y 3 suenan parecido)')
    mov = Counter([x for x in TRANS if x not in ('Empuje', 'Morph') for _ in range(usos[x])] + re.findall(r"entra=\{?['\"](\w+)", t))
    if len(ts) >= 4 and len(mov) < 3: mal.append(f'las transiciones se mueven casi todas igual ({dict(mov)}): combinar Empuje en otras direcciones con otras del catalogo')
    rep = [f'{k} x{v}' for k, v in Counter(x for x in re.findall(r"""name=\{?["'](\w+)""", t) if not x.startswith('t_')).items() if v > 2]
    if rep: mal.append('efectos usados mas de dos veces: ' + ', '.join(rep))
    for m in mal: print('  FALTA:', m)
    print('variedad: ' + ('bien' if not mal else 'NO PASA')); return not mal
if __name__ == '__main__': sys.exit(0 if revisar(sys.argv[1]) else 1)
