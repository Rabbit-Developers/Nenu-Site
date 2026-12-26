# English text of the Terms of Use and Privacy Policy. Same structure as legal_pt.py.

UPDATED = 'Last updated: December 26, 2026'
NOTE = 'This is a translation. If there is any difference, the Portuguese version prevails.'

TERMS = {
 'title': 'Terms of Use',
 'intro': 'These Terms set out the rules for using Nenu, the Windows app made by [COMPANY LEGAL NAME] ("Rabbit Developers", "we"), registered in Brazil under CNPJ no. [CNPJ], with its registered office at [FULL ADDRESS]. By installing or using Nenu, you agree to these Terms. If you do not agree, do not use the app.',
 'sections': [
  ('1. What Nenu is', [
   'Nenu is an "island" at the top of your Windows screen that shows music, calendar, weather, timers, voice commands, AI answers and other features. It runs on your computer and works on 64-bit Windows 10 and Windows 11.',
   'Some features rely on services from other companies, such as Spotify, Google, Microsoft, Todoist, Notion and AI providers. See section 7.',
  ]),
  ('2. Who can use it', [
   'You must be legally able to accept these Terms. People under 18 may only use Nenu with the permission and supervision of a parent or guardian.',
  ]),
  ('3. License', [
   'We grant you a personal, limited, non-exclusive and non-transferable license to install and use Nenu on your computers, within the limit of your license. Nenu is licensed, not sold: the software remains ours.',
   'You may not:',
   '- sell, rent, sublicense or distribute Nenu or modified copies of it;',
   '- try to get around the trial period, license activation or the computer limit;',
   '- reverse engineer, decompile or disassemble the app, except where the law expressly allows it;',
   '- use Nenu for illegal activities or in ways that violate other people’s rights.',
  ]),
  ('4. Free trial', [
   'You can use every feature for free for 14 days, with no credit card. Nenu lets you know before the trial ends. After that, you need to buy a license to keep using it. Your settings stay saved on your computer.',
  ]),
  ('5. Paid license', [
   'The Nenu license is a lifetime license: you pay once, with no subscription and no automatic renewal. The price and the computer limit are listed on the Nenu website and may change. A change does not affect a license you have already bought.',
   'The license gives you every feature on up to 3 computers, including updates for version 1.x. Future major versions (2.0 and later) may be sold separately.',
   'Payments are processed by [PAYMENT PLATFORM]. We do not receive or store your card details. The license is activated with the email address used for the purchase.',
  ]),
  ('6. Right of withdrawal and refunds', [
   'Because the purchase is made online, you may cancel within 7 days of purchase and get your money back, as provided by article 49 of the Brazilian Consumer Defense Code. Just write to [CONTACT EMAIL]. After the refund, the license is deactivated.',
  ]),
  ('7. Third-party services', [
   'When you connect Nenu to another company’s service (for example Spotify, Google Calendar, Outlook, Todoist, Notion, Groq, OpenRouter, Google Gemini, Anthropic, ElevenLabs or Home Assistant), your use of that service is governed by that company’s terms and privacy policy.',
   'Some features require your own account or plan with those services, such as Spotify Premium to play music through the API. API keys are yours and stay on your computer. Any charges from those services are your responsibility.',
   'We do not control those services and are not responsible for their failures, changes or outages. If a service changes or stops working, the Nenu feature that depends on it may stop working.',
  ]),
  ('8. Responsible use', [
   '- Screen and audio recording: tell people and ask for their permission before recording conversations or calls, as the law requires.',
   '- Downloads from links: only download content you have the right to download, and respect copyright and each website’s terms.',
   '- Messages and automations: you are responsible for the content you send through WhatsApp, webhooks or other integrations.',
  ]),
  ('9. Artificial intelligence answers', [
   'AI answers, translations and summaries are generated automatically by the provider you chose and may contain mistakes. Check important information before relying on it. Do not use the answers as medical, legal or financial advice.',
  ]),
  ('10. Updates', [
   'Nenu checks for updates and may download and install them to fix problems, improve security or add new features. We may change or remove features over time. If we remove an essential feature from the license you bought, you can ask for a proportional refund.',
  ]),
  ('11. Intellectual property', [
   'The Nenu name, mascot, icon, design and app code belong to Rabbit Developers. Third-party brands mentioned in Nenu or on the website belong to their owners and are used only to indicate compatibility.',
  ]),
  ('12. Warranties and liability', [
   'We work to make Nenu run well, but we do not guarantee that it will work without any failure or interruption, or on every computer setup.',
   'To the extent permitted by law, we are not liable for indirect damages, lost profits or data loss arising from the use of Nenu, and our total liability is limited to the amount you paid in the previous 12 months. Nothing in these Terms limits the rights granted to you by consumer protection law.',
  ]),
  ('13. Suspension and termination', [
   'You can stop using Nenu at any time and uninstall it. We may deactivate a license in case of fraud, breach of these Terms or a refund, letting you know at the purchase email whenever possible.',
  ]),
  ('14. Changes to these Terms', [
   'We may update these Terms. The date of the last update is shown at the top of the page. Important changes will be announced on the website or in the app before they take effect.',
  ]),
  ('15. Governing law and jurisdiction', [
   'These Terms are governed by the laws of Brazil. The courts of [CITY/STATE] are chosen to settle any disputes, without prejudice to your right, as a consumer, to bring an action in the courts of your place of residence.',
  ]),
  ('16. Contact', [
   'Questions, requests and complaints: [CONTACT EMAIL].',
  ]),
 ],
}

PRIVACY = {
 'title': 'Privacy Policy',
 'intro': 'This Policy explains which data Nenu and the Nenu website use, why, and how you can control it. The data controller is [COMPANY LEGAL NAME] ("Rabbit Developers", "we"), CNPJ no. [CNPJ], with its registered office at [FULL ADDRESS]. We follow the Brazilian General Data Protection Law (Law no. 13,709/2018, LGPD).',
 'sections': [
  ('Summary', [
   '- Nenu runs on your computer and does not require an account.',
   '- We do not sell data, and the app has no trackers or ads.',
   '- Voice commands are recognized on your PC with Whisper. Audio never leaves your computer and is not recorded.',
   '- When you use a feature that relies on another service, such as AI or Spotify, Nenu talks directly to that service. We do not keep a copy.',
  ]),
  ('1. Data that stays on your computer', [
   'This data is stored in Nenu’s folder on your Windows PC and is not sent to us:',
   '- settings, appearance and shortcuts;',
   '- API keys and access tokens (Spotify, Todoist, Notion, AI providers and others), encrypted with Windows’ own data protection;',
   '- AI memories, encrypted, which you can view and delete in Settings (and which only exist if you turn memory on);',
   '- pinned clipboard items (recent history is kept only in memory and disappears when Nenu closes);',
   '- the voice event log (up to the 100 most recent), kept only in memory and cleared when Nenu closes;',
   '- Windows notifications, which Nenu reads on your computer to show them on the island;',
   '- text recognized by OCR (Copy text from the screen), processed by Windows itself without internet;',
   '- screen recordings and downloaded files, saved in the folder you choose.',
   'Uninstalling Nenu and deleting its folder removes this data.',
  ]),
  ('2. Data sent to other services when you use a feature', [
   'To work, some features send the minimum needed directly from your computer to the service in charge. Each service handles this data under its own privacy policy.',
   '- Updates: Nenu checks GitHub for a new version. GitHub receives your IP address and the installed version.',
   '- Weather: your approximate location is found from your IP address (GeoJS) and the forecast comes from Open-Meteo, which receives the coordinates or city.',
   '- Song lyrics: LRCLIB receives the title, artist and album of the song that is playing.',
   '- Currency exchange: ExchangeRate-API and AwesomeAPI receive the currencies you look up.',
   '- Markets: Yahoo Finance receives the quotes you chose and what you type in the search. If it does not respond, Frankfurter and CoinGecko receive the currencies and cryptocurrencies you look up. This only happens while the tab is open.',
   '- "Good morning" news: Google News receives the request for headlines in the chosen language.',
   '- Calendar and tasks: Google Calendar and Outlook receive the request for the calendar link you pasted; Todoist and Notion receive the requests made with your token.',
   '- Quick AI, translation and AI voice commands: the provider you choose (Groq, OpenRouter, Google Gemini or Anthropic) receives the text of your question and the necessary context, such as memories if memory is on. With Ollama, everything stays on your PC.',
   '- Spoken voice: Windows voices work on your computer. If you choose ElevenLabs, it receives the text to be read.',
   '- Music: Spotify receives your account login, searches and playback commands; YouTube receives searches.',
   '- Home and automations: Home Assistant, WhatsApp and webhooks (Zapier, Make, n8n, IFTTT) receive the content you set up to send.',
   '- Voice models: Whisper models are downloaded from Hugging Face the first time.',
   '- Downloads from links: the source website (for example YouTube or Instagram) receives the file request.',
  ]),
  ('3. Purchase and license', [
   'Once the paid license is available, we process your name, purchase email, license type and an identifier for each activated computer, in order to issue the license, enforce the computer limit, provide support and meet tax obligations. Payment is processed by [PAYMENT PLATFORM], and we do not receive your card details.',
  ]),
  ('4. Website', [
   'The Nenu website is hosted by Vercel, which logs technical access data such as IP address, browser and pages visited, for security and operation. The website does not use advertising or tracking cookies. Your language choice is saved in your browser (localStorage) and is not sent to us.',
  ]),
  ('5. Why we use this data (legal bases)', [
   '- To provide Nenu and the features you ask for (performance of a contract).',
   '- To keep the app and website secure and working, including updates (legitimate interest).',
   '- To connect third-party services you choose to turn on (consent, which you can withdraw by disconnecting the service).',
   '- To comply with legal and tax obligations (legal obligation).',
  ]),
  ('6. How long we keep it', [
   'Data on your computer stays until you delete it or uninstall Nenu. Purchase and license data is kept while the license exists and, after that, for the period required by law. Website technical logs follow Vercel’s retention periods.',
  ]),
  ('7. International transfers', [
   'Some services mentioned in this Policy are outside Brazil. When you use them, data may be processed in other countries, under the safeguards set out in the LGPD and in each company’s policies.',
  ]),
  ('8. Your rights', [
   'Under the LGPD, you can ask for confirmation that we process your data, and for access, correction, anonymization, portability and deletion, information about sharing, and withdrawal of consent. To do so, write to [CONTACT EMAIL]. You can also file a complaint with the Brazilian National Data Protection Authority (ANPD).',
  ]),
  ('9. Security', [
   'Keys, tokens and memories are encrypted on your computer. Even so, no system is completely secure. Protect access to Windows with a password and keep your system up to date.',
  ]),
  ('10. Children and teenagers', [
   'Nenu is not directed at children. People under 18 should only use it with the permission of a parent or guardian.',
  ]),
  ('11. Data protection officer and contact', [
   'Data protection officer (DPO): [DPO NAME], [DPO EMAIL].',
   'Other questions: [CONTACT EMAIL].',
  ]),
  ('12. Changes to this Policy', [
   'We may update this Policy when Nenu gets new features or the law changes. The date of the last update is shown at the top of the page. Important changes will be announced on the website or in the app.',
  ]),
 ],
}
