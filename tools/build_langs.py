#!/usr/bin/env python3
"""Gera en/index.html e es/index.html a partir do index.html (português).

O index.html é a fonte. Depois de mudar um texto nele, adicione a tradução em
T abaixo e rode:  python3 tools/build_langs.py
O script avisa qualquer texto visível que ficou sem tradução.
"""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

# português -> (inglês, espanhol)
T = {
 'A ilha do Nenu mostrando música, agenda, timer, comando de voz e o bom dia com o mascote': ('The Nenu island showing music, calendar, timer, a voice command and the good-morning briefing with the mascot', 'La isla de Nenu mostrando música, agenda, temporizador, un comando de voz y los buenos días con la mascota'),
 '“Ok Nenu, bom dia”': ('“Ok Nenu, good morning”', '“Ok Nenu, buenos días”'),
 'Bom dia!': ('Good morning!', '¡Buenos días!'),
 'Notícias': ('News', 'Noticias'),
 '24° ☀ Ensolarado': ('24° ☀ Sunny', '24° ☀ Soleado'),
 'Máx. 28° · sem chuva': ('High 28° · no rain', 'Máx. 28° · sin lluvia'),
 'Agenda': ('Calendar', 'Agenda'),
 '2 reuniões hoje': ('2 meetings today', '2 reuniones hoy'),
 'A primeira às 9:30': ('The first at 9:30', 'La primera a las 9:30'),
 '3 manchetes': ('3 headlines', '3 titulares'),
 'Lidas em voz alta': ('Read out loud', 'Leídos en voz alta'),
 'Nenu para Windows': ('Nenu for Windows', 'Nenu para Windows'),
 'Nenu é uma ilha no topo da tela do Windows 10 e 11: música com letra sincronizada, agenda, clima, timers, comandos de voz, IA rápida com tradução, texto da tela e mais. Teste grátis.':
  ('Nenu is an island at the top of your Windows 10 and 11 screen: music with synced lyrics, calendar, weather, timers, voice commands, quick AI with translation, screen text and more. Free trial.',
   'Nenu es una isla en la parte superior de la pantalla de Windows 10 y 11: música con letra sincronizada, agenda, clima, temporizadores, comandos de voz, IA rápida con traducción, texto de la pantalla y más. Prueba gratis.'),
 'Seções': ('Sections', 'Secciones'),
 'Idioma': ('Language', 'Idioma'),
 'Recursos': ('Features', 'Funciones'),
 'Preços': ('Pricing', 'Precios'),
 'Perguntas': ('FAQ', 'Preguntas'),
 'Planos': ('Plans', 'Planes'),
 'Baixar teste': ('Download trial', 'Descargar prueba'),
 'Conheça o Nenu, versão de teste': ('Meet Nenu, trial version', 'Conoce Nenu, versión de prueba'),
 'Tudo o que importa,': ('Everything that matters,', 'Todo lo que importa,'),
 'no topo da sua tela.': ('at the top of your screen.', 'en la parte superior de tu pantalla.'),
 'Uma ilha no topo do Windows que se abre para a música com letra, a próxima reunião, o clima, o timer, a IA e os seus comandos de voz. E some quando você precisa de espaço.':
  ('An island at the top of Windows that opens up for music with lyrics, your next meeting, the weather, timers, AI and your voice commands. And it gets out of the way when you need the space.',
   'Una isla en la parte superior de Windows que se abre para la música con letra, tu próxima reunión, el clima, el temporizador, la IA y tus comandos de voz. Y desaparece cuando necesitas espacio.'),
 'Baixar teste grátis': ('Download free trial', 'Descargar prueba gratis'),
 'Windows 10 e 11 · 64 bits · sem cartão de crédito': ('Windows 10 and 11 · 64-bit · no credit card', 'Windows 10 y 11 · 64 bits · sin tarjeta de crédito'),
 'A ilha do Nenu mostrando música, agenda, timer e comando de voz': ('The Nenu island showing music, calendar, timer and a voice command', 'La isla de Nenu mostrando música, agenda, temporizador y un comando de voz'),
 'Janela Aberta': ('Open Window', 'Ventana Abierta'),
 'Lua Baixa · Spotify': ('Low Moon · Spotify', 'Luna Baja · Spotify'),
 'e o rádio toca só pra nós': ('and the radio plays just for us', 'y la radio suena solo para nosotros'),
 'deixa a janela aberta': ('leave the window open', 'deja la ventana abierta'),
 'que a noite chega sem pedir': ('the night comes without asking', 'que la noche llega sin pedir'),
 'Em 5 minutos · Google Agenda': ('In 5 minutes · Google Calendar', 'En 5 minutos · Google Calendar'),
 'Reunião do projeto': ('Project meeting', 'Reunión del proyecto'),
 'Entrar': ('Join', 'Unirse'),
 'Pomodoro · foco 2 de 4': ('Pomodoro · focus 2 of 4', 'Pomodoro · foco 2 de 4'),
 'Ouvindo…': ('Listening…', 'Escuchando…'),
 '“Ok Nenu, toca Coldplay”': ('“Ok Nenu, play Coldplay”', '“Ok Nenu, pon Coldplay”'),
 'Funciona com o que você já usa': ('Works with what you already use', 'Funciona con lo que ya usas'),
 'Google Agenda': ('Google Calendar', 'Google Calendar'),
 'Uma ilha. Tudo à mão.': ('One island. Everything at hand.', 'Una isla. Todo a mano.'),
 'Em repouso, o Nenu é só uma pílula preta com a hora e o clima. Quando algo acontece, ela se abre':
  ('At rest, Nenu is just a black pill with the time and the weather. When something happens, it opens up', 'En reposo, Nenu es solo una píldora negra con la hora y el clima. Cuando pasa algo, se abre'),
 'no tamanho certo': ('to just the right size', 'al tamaño justo'),
 'e volta a encolher depois.': ('and shrinks back afterwards.', 'y vuelve a encogerse después.'),
 'Música com letra sincronizada': ('Music with synced lyrics', 'Música con letra sincronizada'),
 'Spotify, YouTube Music, Apple Music, Deezer e navegadores. Capa, controles e a letra linha por linha, com a cor da barra tirada do álbum.':
  ('Spotify, YouTube Music, Apple Music, Deezer and browsers. Cover art, controls and lyrics line by line, with the bar color taken from the album.',
   'Spotify, YouTube Music, Apple Music, Deezer y navegadores. Portada, controles y la letra línea por línea, con el color de la barra sacado del álbum.'),
 '“Ok Nenu”': ('“Ok Nenu”', '“Ok Nenu”'),
 'Abra apps, ajuste o volume de cada programa e peça uma música pelo nome: “toca Coldplay” começa no Spotify ou no YouTube. O reconhecimento roda no seu PC.':
  ('Open apps, set the volume of each program and ask for a song by name: “play Coldplay” starts it on Spotify or YouTube. Speech recognition runs on your PC.',
   'Abre apps, ajusta el volumen de cada programa y pide una canción por su nombre: “pon Coldplay” empieza en Spotify o YouTube. El reconocimiento funciona en tu PC.'),
 'IA rápida e tradução': ('Quick AI and translation', 'IA rápida y traducción'),
 'Ctrl+Alt+I abre uma pergunta direto na ilha, com resposta na hora. Aperte Tab para traduzir: o Nenu descobre o idioma e mostra o original e a tradução lado a lado. Funciona com Groq, OpenRouter e Gemini, que têm planos gratuitos, ou com um modelo no seu PC.':
  ('Ctrl+Alt+I opens a question right in the island, with an instant answer. Press Tab to translate: Nenu detects the language and shows the original and the translation side by side. Works with Groq, OpenRouter and Gemini, which have free plans, or with a model on your PC.',
   'Ctrl+Alt+I abre una pregunta directamente en la isla, con respuesta al instante. Pulsa Tab para traducir: Nenu detecta el idioma y muestra el original y la traducción lado a lado. Funciona con Groq, OpenRouter y Gemini, que tienen planes gratuitos, o con un modelo en tu PC.'),
 'Bom dia': ('Good morning', 'Buenos días'),
 '“Ok Nenu, bom dia” mostra em tela cheia o clima, a agenda e as manchetes do dia, no idioma em que você falou, com o mascote lendo para você.':
  ('“Ok Nenu, good morning” shows the weather, your calendar and the day’s headlines in full screen, in the language you spoke, with the mascot reading them to you.',
   '“Ok Nenu, buenos días” muestra a pantalla completa el clima, la agenda y los titulares del día, en el idioma en que hablaste, con la mascota leyéndolos para ti.'),
 'Copiar texto da tela': ('Copy text from the screen', 'Copiar texto de la pantalla'),
 'Ctrl+Alt+O e arraste sobre qualquer parte da tela: o texto vai para a área de transferência. Funciona sem internet, com o OCR do próprio Windows.':
  ('Press Ctrl+Alt+O and drag over any part of the screen: the text goes to your clipboard. Works offline, using Windows’ own OCR.',
   'Pulsa Ctrl+Alt+O y arrastra sobre cualquier parte de la pantalla: el texto va al portapapeles. Funciona sin internet, con el OCR del propio Windows.'),
 'Agenda e tarefas': ('Calendar and tasks', 'Agenda y tareas'),
 'Google Agenda, Outlook, Notion e Todoist, com aviso antes da reunião e botão para entrar. Edite eventos e tarefas sem sair da ilha.':
  ('Google Calendar, Outlook, Notion and Todoist, with a heads-up before meetings and a button to join. Edit events and tasks without leaving the island.',
   'Google Calendar, Outlook, Notion y Todoist, con aviso antes de la reunión y botón para unirte. Edita eventos y tareas sin salir de la isla.'),
 'Clima': ('Weather', 'Clima'),
 'Temperatura, previsão por hora, fase da lua, nascer e pôr do sol e alerta de chuva.':
  ('Temperature, hourly forecast, moon phase, sunrise and sunset, and rain alerts.', 'Temperatura, pronóstico por hora, fase lunar, salida y puesta del sol y aviso de lluvia.'),
 'Pomodoro e timer': ('Pomodoro and timer', 'Pomodoro y temporizador'),
 'Visíveis na barra o tempo todo, com sons que você escolhe.': ('Always visible in the bar, with sounds you choose.', 'Siempre visibles en la barra, con sonidos que tú eliges.'),
 'Gravação de tela': ('Screen recording', 'Grabación de pantalla'),
 'Tela ou só voz, com áudio do sistema e microfone, em um clique.': ('Screen or voice only, with system audio and microphone, in one click.', 'Pantalla o solo voz, con audio del sistema y micrófono, en un clic.'),
 'Casa e automações': ('Home and automations', 'Casa y automatizaciones'),
 '“Liga a luz da sala” com o Home Assistant, mensagens prontas no WhatsApp e atalhos de voz para Zapier, Make, n8n e IFTTT.':
  ('“Turn on the living room light” with Home Assistant, ready-made WhatsApp messages and voice shortcuts for Zapier, Make, n8n and IFTTT.',
   '“Enciende la luz del salón” con Home Assistant, mensajes listos en WhatsApp y atajos de voz para Zapier, Make, n8n e IFTTT.'),
 'Mascote do seu jeito': ('Your own mascot', 'Mascota a tu estilo'),
 'O mascote que ouve, pensa e responde ganha chapéus, óculos, auréola e outros acessórios.':
  ('The mascot that listens, thinks and answers can wear hats, glasses, a halo and other accessories.', 'La mascota que escucha, piensa y responde puede llevar sombreros, gafas, aureola y otros accesorios.'),
 'E mais um monte de coisa': ('And a whole lot more', 'Y mucho más'),
 'Calculadora e conversor de moedas ao vivo, apps rápidos, área de transferência, bandeja de arquivos com Quick Share, downloads arrastando um link do YouTube ou do Instagram, bateria dos fones e mouses Bluetooth e o mascote do Claude Code. A ilha some sozinha em jogos e vídeos em tela cheia.':
  ('Calculator and live currency converter, quick apps, clipboard, a file tray with Quick Share, downloads by dragging a YouTube or Instagram link, battery for Bluetooth headphones and mice, and the Claude Code mascot. The island hides itself in full-screen games and videos.',
   'Calculadora y conversor de divisas en vivo, apps rápidas, portapapeles, bandeja de archivos con Quick Share, descargas arrastrando un enlace de YouTube o Instagram, batería de auriculares y ratones Bluetooth y la mascota de Claude Code. La isla se oculta sola en juegos y vídeos a pantalla completa.'),
 'Simples, para todo mundo.': ('Simple, for everyone.', 'Simple, para todos.'),
 'Teste tudo de graça. Se gostar, escolha o plano que': ('Try everything for free. If you like it, pick the plan that', 'Pruébalo todo gratis. Si te gusta, elige el plan que'),
 'combina com você': ('suits you', 'va contigo'),
 'Cobrança anual': ('Annual billing', 'Facturación anual'),
 'Anual': ('Yearly', 'Anual'),
 '2 meses grátis ✨': ('2 months free ✨', '2 meses gratis ✨'),
 'Teste': ('Trial', 'Prueba'),
 'Para conhecer o Nenu sem compromisso.': ('Get to know Nenu, no strings attached.', 'Para conocer Nenu sin compromiso.'),
 'Grátis': ('Free', 'Gratis'),
 'por 14 dias': ('for 14 days', 'por 14 días'),
 'sem cartão de crédito': ('no credit card', 'sin tarjeta de crédito'),
 'Todos os recursos liberados': ('All features unlocked', 'Todas las funciones desbloqueadas'),
 'Música, agenda, clima e timers': ('Music, calendar, weather and timers', 'Música, agenda, clima y temporizadores'),
 'Comandos de voz no seu PC': ('Voice commands on your PC', 'Comandos de voz en tu PC'),
 'Atualizações durante o teste': ('Updates during the trial', 'Actualizaciones durante la prueba'),
 'Mais escolhido': ('Most popular', 'Más elegido'),
 'Para usar todo dia, com tudo o que vier pela frente.': ('For everyday use, with everything that comes next.', 'Para usar a diario, con todo lo que venga.'),
 'R$ 9,90': ('R$ 9.90', 'R$ 9,90'),
 '/ mês': ('/ month', '/ mes'),
 '/ ano': ('/ year', '/ año'),
 'equivale a R$ 8,25 por mês': ('about R$ 8.25 a month', 'equivale a R$ 8,25 al mes'),
 'Em breve': ('Coming soon', 'Próximamente'),
 'Tudo do teste, sem prazo': ('Everything in the trial, no time limit', 'Todo lo de la prueba, sin límite de tiempo'),
 'Novos recursos assim que saem': ('New features as soon as they ship', 'Nuevas funciones en cuanto salen'),
 'Temas e paletas de cor': ('Themes and color palettes', 'Temas y paletas de color'),
 'Até 2 computadores': ('Up to 2 computers', 'Hasta 2 ordenadores'),
 'Suporte por e-mail': ('Email support', 'Soporte por correo'),
 'Vitalício': ('Lifetime', 'De por vida'),
 'Pague uma vez e use para sempre.': ('Pay once, use it forever.', 'Paga una vez y úsalo para siempre.'),
 'uma vez': ('once', 'una vez'),
 'sem mensalidade': ('no subscription', 'sin mensualidad'),
 'Tudo do Pro, para sempre': ('Everything in Pro, forever', 'Todo lo de Pro, para siempre'),
 'Atualizações da versão 1.x': ('Updates for version 1.x', 'Actualizaciones de la versión 1.x'),
 'Até 3 computadores': ('Up to 3 computers', 'Hasta 3 ordenadores'),
 'Suporte prioritário': ('Priority support', 'Soporte prioritario'),
 'Versão de teste: preços e planos ainda podem mudar.': ('Trial version: prices and plans may still change. Prices in Brazilian reais (R$).', 'Versión de prueba: los precios y planes aún pueden cambiar. Precios en reales brasileños (R$).'),
 'Antes de baixar.': ('Before you download.', 'Antes de descargar.'),
 'O que acontece quando o teste acaba?': ('What happens when the trial ends?', '¿Qué pasa cuando termina la prueba?'),
 'O Nenu avisa antes. Depois dos 14 dias, você escolhe um plano para continuar usando. Suas configurações ficam guardadas.':
  ('Nenu lets you know beforehand. After 14 days, you pick a plan to keep using it. Your settings are kept.', 'Nenu te avisa antes. Después de los 14 días, eliges un plan para seguir usándolo. Tu configuración se guarda.'),
 'Funciona no Windows 10?': ('Does it work on Windows 10?', '¿Funciona en Windows 10?'),
 'Sim. O Nenu roda no Windows 10 e 11 de 64 bits. Não precisa de conta para usar.':
  ('Yes. Nenu runs on 64-bit Windows 10 and 11. No account needed.', 'Sí. Nenu funciona en Windows 10 y 11 de 64 bits. No necesitas una cuenta.'),
 'O comando de voz manda meu áudio para a internet?': ('Does the voice command send my audio to the internet?', '¿El comando de voz envía mi audio a internet?'),
 'Não. O reconhecimento roda no seu computador com o Whisper. Nenhum áudio sai do PC, e o modo de voz vem desligado.':
  ('No. Recognition runs on your computer with Whisper. No audio leaves your PC, and voice mode is off by default.', 'No. El reconocimiento funciona en tu ordenador con Whisper. Ningún audio sale del PC, y el modo de voz viene desactivado.'),
 'Preciso pagar para usar a IA rápida?': ('Do I have to pay to use the quick AI?', '¿Tengo que pagar para usar la IA rápida?'),
 'Não. Ela funciona com as chaves gratuitas do Groq, do OpenRouter ou do Gemini, ou com um modelo rodando no seu PC. As chaves ficam criptografadas só no seu computador, e se um serviço não responder, o Nenu tenta o próximo.':
  ('No. It works with free keys from Groq, OpenRouter or Gemini, or with a model running on your PC. Keys are stored encrypted on your computer only, and if one service doesn’t answer, Nenu tries the next.',
   'No. Funciona con las claves gratuitas de Groq, OpenRouter o Gemini, o con un modelo en tu PC. Las claves se guardan cifradas solo en tu ordenador, y si un servicio no responde, Nenu prueba el siguiente.'),
 'O Nenu deixa o computador lento?': ('Does Nenu slow down my computer?', '¿Nenu hace lento el ordenador?'),
 'Não deveria. Parado, ele fica perto de 0% de CPU e pausa as animações quando a ilha está recolhida.':
  ('It shouldn’t. When idle it sits near 0% CPU and pauses animations while the island is collapsed.', 'No debería. En reposo usa cerca del 0% de CPU y pausa las animaciones cuando la isla está recogida.'),
 'O Windows mostrou um aviso ao abrir. É seguro?': ('Windows showed a warning when opening it. Is it safe?', 'Windows mostró un aviso al abrirlo. ¿Es seguro?'),
 'O app ainda não tem assinatura digital, então o SmartScreen pode avisar. Clique em':
  ('The app isn’t digitally signed yet, so SmartScreen may warn you. Click', 'La app aún no tiene firma digital, así que SmartScreen puede avisar. Haz clic en'),
 'Mais informações': ('More info', 'Más información'),
 'e depois em': ('and then', 'y luego en'),
 'Executar assim mesmo': ('Run anyway', 'Ejecutar de todas formas'),
 'Pare de trocar de janela.': ('Stop switching windows.', 'Deja de cambiar de ventana.'),
 'Comece o teste grátis de 14 dias. Sem cartão de crédito.': ('Start your free 14-day trial. No credit card.', 'Empieza la prueba gratis de 14 días. Sin tarjeta de crédito.'),
 'Baixar agora': ('Download now', 'Descargar ahora'),
 'Uma ilha no topo da tela do Windows.': ('An island at the top of your Windows screen.', 'Una isla en la parte superior de la pantalla de Windows.'),
 'Produto': ('Product', 'Producto'),
 'Comunidade': ('Community', 'Comunidad'),
 'Relatar problema': ('Report a problem', 'Informar un problema'),
 'Novidades': ('What’s new', 'Novedades'),
 'Legal': ('Legal', 'Legal'),
 'Termos': ('Terms', 'Términos'),
 'Privacidade': ('Privacy', 'Privacidad'),
 'Copyright © 2026 Rabbit Developers. Todos os direitos reservados.': ('Copyright © 2026 Rabbit Developers. All rights reserved.', 'Copyright © 2026 Rabbit Developers. Todos los derechos reservados.'),
}
# textos que não se traduzem (nomes, horários, preços iguais)
KEEP = {'Nenu','Instagram','Spotify','YouTube Music','Outlook','Notion','Todoist','Pro','R$ 149','R$ 99','GitHub','14:30 – 15:15 · Meet','PT','EN','ES'}
LOCALE = {'en': 'en-US', 'es': 'es-ES'}
HTML_LANG = {'en': 'en', 'es': 'es'}

def build(lang):
    i = 0 if lang == 'en' else 1
    s = (ROOT / 'index.html').read_text(encoding='utf-8')
    missing = set()
    head, body = s.split('<body', 1)
    # separa scripts, svgs e estilos para não mexer neles
    parts = re.split(r'(<script[\s\S]*?</script>|<svg[\s\S]*?</svg>|<style[\s\S]*?</style>)', body)

    def tr_text(m):
        raw = m.group(1); t = raw.strip()
        if not t or not re.search('[A-Za-zÀ-ú]', t): return m.group(0)
        if t in T: return raw.replace(t, T[t][i])
        if t not in KEEP: missing.add(t)
        return m.group(0)

    def tr_attr(m):
        name, v = m.group(1), m.group(2)
        if v in T: return f'{name}="{T[v][i]}"'
        if v and re.search('[a-zà-ú]{3}', v) and v not in KEEP and name not in ('data-m', 'data-y'): missing.add(v)
        return m.group(0)

    for k, p in enumerate(parts):
        if k % 2: continue
        p = re.sub(r'(?:(?<=>)|\A)([^<>]+)(?=<|\Z)', tr_text, p)
        p = re.sub(r'\b(content|aria-label|alt|title|data-m|data-y)="([^"]*)"', tr_attr, p)
        parts[k] = p
    body = ''.join(parts)
    head = re.sub(r'<title>([^<]*)</title>', lambda m: f'<title>{T[m.group(1)][i]}</title>', head)
    head = re.sub(r'(<meta name="description" content=")([^"]*)"', lambda m: m.group(1) + T[m.group(2)][i] + '"', head)
    out = head + '<body' + body
    out = out.replace('<html lang="pt-BR">', f'<html lang="{HTML_LANG[lang]}">', 1)
    out = out.replace("toLocaleTimeString('pt-BR'", f"toLocaleTimeString('{LOCALE[lang]}'")
    out = out.replace('data-page-lang="pt"', f'data-page-lang="{lang}"')
    legal = {'en': ('/en/terms/', '/en/privacy/'), 'es': ('/es/terminos/', '/es/privacidad/')}[lang]
    out = out.replace('href="/termos/"', f'href="{legal[0]}"').replace('href="/privacidade/"', f'href="{legal[1]}"')
    (ROOT / lang).mkdir(exist_ok=True)
    (ROOT / lang / 'index.html').write_text(out, encoding='utf-8')
    return missing

bad = False
for lang in ('en', 'es'):
    miss = build(lang)
    if miss:
        bad = True
        print(f'[{lang}] sem tradução:'); [print('  ', m) for m in sorted(miss)]
print('ok' if not bad else 'faltam traduções')
sys.exit(1 if bad else 0)
