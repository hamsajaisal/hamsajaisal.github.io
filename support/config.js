// Support page settings. Edit this file to add projects or change the server address.
window.SUPPORT_CONFIG = {
  // Server address (no slash at the end). This is the Cloudflare Worker that forwards to Railway,
  // because some internet providers in India block *.railway.app addresses.
  apiBase: "https://support-desk.hamsajaisal.workers.dev",

  // Projects in the dropdown.
  // key: used in links (?project=key) and matched against the GitHub Pages path
  //      (hamsajaisal.github.io/<repo>/). Case and dashes are ignored when matching.
  // aliases: other repo names / keys that should select this project.
  projects: [
    { key: "general", ml: "പൊതുവായത് / മറ്റുള്ളവ", en: "General / Other" },
    { key: "magic-home-tour", ml: "മാജിക് ഹോം ടൂർ (USS)", en: "Magic Home Tour (USS)", aliases: ["magic-home-tour-test"] },
    { key: "puzzlora", ml: "പസിലോറ", en: "Puzzlora" },
    { key: "vi-teacher-toolkit", ml: "VI Teachers Toolkit (Android)", en: "VI Teachers Toolkit (Android)" },
    { key: "qibla-finder", ml: "ഖിബ്‌ല ഫൈൻഡർ (Android)", en: "Qibla Finder (Android)" },
    { key: "samayam", ml: "സമയം (ടൈംടേബിൾ)", en: "Samayam (Timetable)" },
    { key: "accessible-blackboard", ml: "Accessible Blackboard", en: "Accessible Blackboard" },
    { key: "mid-day-meal-register", ml: "ഉച്ചഭക്ഷണ രജിസ്റ്റർ", en: "Mid Day Meal Register" },
    { key: "choco-math", ml: "ചോക്കോ മാത്ത്", en: "Choco Math" },
    { key: "family-word-puzzle", ml: "ഫാമിലി വേഡ് പസിൽ", en: "Family Word Puzzle" },
    { key: "interactive-periodic-table", ml: "പീരിയോഡിക് ടേബിൾ", en: "Interactive Periodic Table" },
    { key: "earth-revolution", ml: "ഭൂമിയുടെ പരിക്രമണം", en: "Earth Revolution" },
    { key: "earth-rotation", ml: "ഭൂമിയുടെ ഭ്രമണം", en: "Earth Rotation" },
    { key: "eye-model", ml: "കണ്ണിന്റെ മാതൃക", en: "Eye Model" },
    { key: "india-map-for-vi", ml: "ഇന്ത്യ ഭൂപടം (VI)", en: "India Map for VI" },
    { key: "india-physical-map", ml: "ഇന്ത്യ: ഭൂപ്രകൃതി മാപ്പ്", en: "India Physical Map" },
    { key: "little-kerala", ml: "ലിറ്റിൽ കേരള", en: "Little Kerala" },
    { key: "school-evm", ml: "സ്കൂൾ EVM", en: "School EVM", aliases: ["school_evm"] },
    { key: "accessible-audiobook-player", ml: "Accessible Audiobook Player", en: "Accessible Audiobook Player" },
    { key: "youtube-accessible-downloader", ml: "YouTube Accessible Downloader", en: "YouTube Accessible Downloader" },
    { key: "accessible-nekogram", ml: "Accessible Nekogram", en: "Accessible Nekogram" },
    { key: "quran-malayalam-bot", ml: "ഖുർആൻ മലയാളം ബോട്ട്", en: "Quran Malayalam Bot" },
    { key: "vijnanadeepam-bot", ml: "വിജ്ഞാനദീപം ബോട്ട്", en: "Vijnanadeepam Bot", aliases: ["vijnanadeepambot"] },
    { key: "prepsphere", ml: "പ്രെപ്‌സ്ഫിയർ (പരീക്ഷാ പരിശീലനം)", en: "PrepSphere — Competitive Exam Preparation Hub" }
  ]
};
