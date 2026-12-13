# 將 seed.json（初始 9 天內容）嵌入 index.template.html，產生 index.html
import pathlib
here = pathlib.Path(__file__).parent
seed = (here / 'seed.json').read_text(encoding='utf-8').replace('</', '<\\/')
tpl = (here / 'index.template.html').read_text(encoding='utf-8')
(here.parent / 'index.html').write_text(tpl.replace('/*SEED*/null', seed), encoding='utf-8')
