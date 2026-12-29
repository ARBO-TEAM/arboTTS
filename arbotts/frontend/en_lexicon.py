"""English code-switching lexicon and Indonesian-English affix splitter.

Self-contained MIT-licensed module with no external dependencies for
automatic bilingual Indonesian-English code-switching detection in ArboTTS.
"""

from __future__ import annotations

import re

# Common Indonesian words and Indonesian-English homographs that must NEVER
# be classified as English code-switch tokens.
_ID_PROTECTED_WORDS: frozenset[str] = frozenset({
    "air", "aku", "apa", "api", "area", "asal", "atau", "awal",
    "baik", "ban", "bank", "baru", "basa", "batu", "bawa", "beli",
    "beri", "biar", "bila", "bisa", "bola", "bos", "buah", "buat",
    "buka", "buku", "cara", "cuma", "dan", "dana", "dari", "data",
    "desa", "di", "dia", "diri", "dua", "dulu", "efek", "enak",
    "film", "foto", "gaji", "gas", "gaya", "gigi", "gula", "guru",
    "hari", "hati", "hobi", "ibu", "ide", "ikan", "ikut", "ilmu",
    "info", "ini", "inti", "isi", "itu", "jadi", "jaga", "jam",
    "jauh", "jika", "jiwa", "jual", "juga", "kaca", "kafe", "kain",
    "kaki", "kala", "kali", "kami", "kamu", "kan", "kata", "kaya",
    "kayu", "ke", "keju", "kini", "kiri", "kita", "kode", "kopi",
    "kos", "kota", "kue", "lagi", "lagu", "lain", "laku", "lalu",
    "lama", "lap", "las", "laut", "lima", "luar", "luas", "lucu",
    "luka", "lupa", "maaf", "main", "maju", "maka", "mama", "mana",
    "map", "mari", "mas", "masa", "mata", "mati", "mau", "meja",
    "menu", "mini", "modal", "mode", "model", "muda", "muka", "mula", "mutu", "naik",
    "nama", "nasi", "nota", "obat", "oke", "oleh", "pada", "pagi",
    "paha", "paku", "papa", "para", "pas", "pati", "peka", "pena",
    "peta", "peti", "pipi", "pita", "pola", "pos", "pria", "puas",
    "pula", "pura", "raga", "raja", "rapi", "rasa", "rata", "ribu",
    "roda", "roti", "rugi", "rupa", "rusa", "saat", "saja", "sama",
    "sana", "sapi", "sari", "sate", "satu", "saya", "segi", "semi",
    "seni", "seri", "seru", "siap", "siku", "sini", "sisa", "sisi",
    "situ", "soal", "sofa", "solo", "sore", "suci", "suhu", "suka",
    "suku", "susu", "tadi", "tahu", "tali", "tamu", "tani", "tap",
    "tapi", "tari", "tas", "tata", "tawa", "tebu", "tepi", "teri",
    "tiba", "tiga", "tip", "tisu", "toko", "top", "topi", "tua",
    "tuan", "tugu", "tuju", "tuli", "tuna", "uang", "ubah", "udah",
    "uji", "ukur", "ular", "ulas", "ulat", "umat", "umum", "umur",
    "ungu", "unik", "unit", "upah", "urai", "urat", "urus", "usia",
    "usir", "usul", "usus", "utuh", "utus", "visa", "wali", "yang",
    "zat", "zona",
    # Additional high-frequency Indonesian words to protect from heuristics
    "halo", "selamat", "terima", "kasih", "tolong", "tidak", "belum",
    "sudah", "terus", "memang", "bener", "kerja", "sebelum", "sesudah",
    "karena", "dengan", "untuk", "dalam", "seperti", "sekarang", "kemarin",
    "besok", "nanti", "selalu", "pernah", "semua", "setiap", "beberapa",
    "banyak", "sedikit", "besar", "kecil", "panjang", "pendek", "cepat",
    "lambat", "mudah", "sulit", "bagus", "buruk", "benar", "salah",
    "rendam", "tempe", "jahe", "lele", "gue", "dong", "deh", "sih",
    "nih", "tuh", "kok", "hanya", "tanya", "punya", "akhirnya",
    "sebenarnya", "keadaan", "keadilan", "keamanan", "keaktifan",
    "keakraban", "seakan", "seadanya", "reaksi", "reaktor", "kooperasi",
    "zoologi", "bahas", "harus", "malam", "siang", "tim", "plus", "bus",
})

_RAW_EN_CODE_SWITCH_WORDS: frozenset[str] = frozenset({
    # Function words, pronouns, determiners, conjunctions, prepositions
    "the", "is", "are", "was", "were", "be", "been", "being", "am",
    "i", "you", "we", "they", "he", "she", "it", "me", "him", "her", "us", "them",
    "my", "your", "our", "their", "his", "its", "mine", "yours", "ours", "theirs",
    "myself", "yourself", "ourselves", "themselves", "himself", "herself", "itself",
    "this", "that", "these", "those",
    "and", "or", "but", "if", "so", "because", "although", "though", "unless", "whether",
    "for", "from", "with", "without", "about", "into", "onto", "over", "under",
    "after", "before", "between", "among", "during", "since", "until", "while",
    "through", "across", "against", "around", "behind", "below", "beneath", "beside",
    "beyond", "inside", "outside", "toward", "towards", "upon", "within", "near",
    "where", "when", "what", "which", "who", "whom", "whose", "why", "how",
    "all", "some", "any", "more", "most", "much", "many", "other", "another",
    "each", "every", "both", "few", "several", "enough", "none", "neither", "either",
    "only", "even", "also", "too", "very", "well", "still", "yet", "already",
    "just", "really", "totally", "actually", "basically", "literally", "probably",
    "maybe", "perhaps", "definitely", "certainly", "obviously", "seriously",
    "honestly", "exactly", "simply", "clearly", "quickly", "slowly", "easily",
    "directly", "finally", "recently", "currently", "usually", "normally",
    "especially", "generally", "specifically", "immediately", "automatically",
    "manually", "completely", "entirely", "mostly", "nearly", "almost", "quite",
    "rather", "pretty", "super", "extra", "ultra",

    # Conversational words, greetings, affirmations, common adjectives
    "please", "sorry", "thanks", "thank", "welcome", "hello", "hey", "hi", "bye",
    "goodbye", "cheers", "congrats", "congratulations", "excuse", "pardon",
    "yes", "yeah", "yep", "no", "nope", "ok", "okay", "sure", "fine", "alright",
    "right", "wrong", "true", "false", "correct", "incorrect", "valid", "invalid",
    "good", "great", "nice", "cool", "awesome", "amazing", "wonderful", "perfect",
    "excellent", "fantastic", "brilliant", "solid", "smooth", "clean", "clear",
    "bad", "worse", "worst", "best", "better", "poor", "terrible", "broken",
    "fast", "faster", "fastest", "slow", "slower", "slowest", "tight", "loose",
    "easy", "easier", "easiest", "hard", "harder", "hardest", "tough", "tricky",
    "ready", "done", "busy", "free", "available", "unavailable", "pending",
    "open", "close", "closed", "active", "inactive", "enabled", "disabled",
    "high", "higher", "highest", "low", "lower", "lowest", "big", "bigger",
    "small", "smaller", "large", "larger", "huge", "tiny", "long", "longer",
    "short", "shorter", "wide", "narrow", "deep", "heavy", "light", "dark",
    "full", "empty", "blank", "fresh", "new", "newer", "newest", "old", "older",
    "latest", "current", "previous", "next", "first", "second", "third", "last",
    "final", "initial", "primary", "secondary", "default", "optional", "required",
    "simple", "complex", "quick", "direct", "indirect", "official", "unofficial",
    "public", "private", "internal", "external", "global", "local", "remote",
    "custom", "auto", "automatic", "manual", "smart", "hybrid", "native",
    "static", "dynamic", "async", "sync", "stable", "unstable", "safe", "unsafe",
    "secure", "insecure", "clean", "dirty", "raw", "pure", "real", "fake",
    "green", "red", "blue", "white", "black", "yellow", "orange", "purple", "gray", "grey",
    "happy", "sad", "angry", "tired", "excited", "nervous", "worried", "proud",
    "important", "urgent", "critical", "major", "minor", "normal", "special",
    "common", "rare", "popular", "famous", "useful", "helpful", "useless",
    "possible", "impossible", "likely", "unlikely", "similar", "different",
    "same", "exact", "equal", "unique", "single", "double", "triple", "multiple",

    # Auxiliaries and high-frequency verbs
    "have", "has", "had", "having", "do", "does", "did", "doing",
    "will", "would", "can", "could", "should", "must", "might", "may", "shall",
    "get", "gets", "got", "gotten", "getting",
    "give", "gives", "gave", "given", "giving",
    "take", "takes", "took", "taken", "taking",
    "come", "comes", "came", "coming",
    "go", "goes", "went", "gone", "going",
    "see", "sees", "saw", "seen", "seeing",
    "look", "looks", "looked", "looking",
    "find", "finds", "found", "finding",
    "keep", "keeps", "kept", "keeping",
    "let", "lets", "letting",
    "put", "puts", "putting",
    "set", "sets", "setting", "settings",
    "try", "tries", "tried", "trying",
    "use", "uses", "used", "using",
    "work", "works", "worked", "working",
    "help", "helps", "helped", "helping",
    "show", "shows", "showed", "shown", "showing",
    "tell", "tells", "told", "telling",
    "ask", "asks", "asked", "asking",
    "feel", "feels", "felt", "feeling",
    "seem", "seems", "seemed",
    "leave", "leaves", "left", "leaving",
    "move", "moves", "moved", "moving",
    "play", "plays", "played", "playing",
    "pay", "pays", "paid", "paying",
    "meet", "meets", "met", "meeting", "meetings",
    "include", "includes", "included", "including",
    "continue", "continues", "continued", "continuing",
    "change", "changes", "changed", "changing",
    "watch", "watches", "watched", "watching",
    "speak", "speaks", "spoke", "spoken", "speaking",
    "listen", "listens", "listened", "listening",
    "know", "knows", "knew", "known", "knowing",
    "think", "thinks", "thought", "thinking",
    "need", "needs", "needed", "needing",
    "want", "wants", "wanted", "wanting",
    "forget", "forgets", "forgot", "forgotten", "forgetting",
    "remember", "remembers", "remembered", "remembering",
    "understand", "understands", "understood", "understanding",
    "believe", "believes", "believed",
    "expect", "expects", "expected", "expecting",
    "hope", "hopes", "hoped", "hoping",
    "wish", "wishes", "wished",
    "mean", "means", "meant", "meaning",
    "call", "calls", "called", "calling",
    "talk", "talks", "talked", "talking",
    "say", "says", "said", "saying",
    "hear", "hears", "heard", "hearing",
    "bring", "brings", "brought", "bringing",
    "hold", "holds", "held", "holding",
    "turn", "turns", "turned", "turning",
    "break", "breaks", "broke", "broken", "breaking",
    "spend", "spends", "spent", "spending",
    "grow", "grows", "grew", "grown", "growing",
    "win", "wins", "won", "winning",
    "lose", "loses", "lost", "losing",
    "buy", "buys", "bought", "buying",
    "sell", "sells", "sold", "selling",
    "choose", "chooses", "chose", "chosen", "choosing",
    "pick", "picks", "picked", "picking",
    "drop", "drops", "dropped", "dropping",
    "miss", "misses", "missed", "missing",
    "pass", "passes", "passed", "passing",
    "fail", "fails", "failed", "failing", "failure",
    "reach", "reaches", "reached", "reaching",
    "join", "joins", "joined", "joining",
    "stay", "stays", "stayed", "staying",
    "allow", "allows", "allowed", "allowing",
    "block", "blocks", "blocked", "blocking",
    "skip", "skips", "skipped", "skipping",
    "switch", "switches", "switched", "switching",
    "match", "matches", "matched", "matching",
    "catch", "catches", "caught", "catching",
    "handle", "handles", "handled", "handling",
    "manage", "manages", "managed", "managing",
    "prepare", "prepares", "prepared", "preparing",
    "finish", "finishes", "finished", "finishing",
    "start", "starts", "started", "starting",
    "stop", "stops", "stopped", "stopping",
    "pause", "pauses", "paused", "pausing",
    "resume", "resumes", "resumed", "resuming",
    "wait", "waits", "waited", "waiting",

    # Actions in software, office, digital workflows
    "check", "checks", "checked", "checking",
    "send", "sends", "sent", "sending",
    "reply", "replies", "replied", "replying",
    "forward", "forwards", "forwarded",
    "read", "reads", "reading",
    "write", "writes", "wrote", "written", "writing",
    "edit", "edits", "edited", "editing",
    "save", "saves", "saved", "saving",
    "delete", "deletes", "deleted", "deleting",
    "remove", "removes", "removed", "removing",
    "add", "adds", "added", "adding",
    "create", "creates", "created", "creating",
    "make", "makes", "made", "making",
    "build", "builds", "built", "building",
    "run", "runs", "ran", "running",
    "test", "tests", "tested", "testing",
    "fix", "fixes", "fixed", "fixing",
    "push", "pushes", "pushed", "pushing",
    "pull", "pulls", "pulled", "pulling",
    "commit", "commits", "committed", "committing",
    "merge", "merges", "merged", "merging",
    "rebase", "revert", "cherry", "stash", "clone", "fork", "fetch",
    "review", "reviews", "reviewed", "reviewing",
    "deploy", "deploys", "deployed", "deploying", "deployment",
    "release", "releases", "released", "releasing",
    "ship", "ships", "shipped", "shipping",
    "launch", "launches", "launched", "launching",
    "publish", "publishes", "published", "publishing",
    "update", "updates", "updated", "updating",
    "upgrade", "upgrades", "upgraded", "upgrading",
    "downgrade", "rollback", "migrate", "migration",
    "upload", "uploads", "uploaded", "uploading",
    "download", "downloads", "downloaded", "downloading",
    "install", "installs", "installed", "installing",
    "uninstall", "setup", "config", "configure", "configured", "configuration",
    "sync", "synced", "syncing", "backup", "backups", "restore", "restored",
    "reset", "restart", "reboot", "reload", "refresh",
    "login", "logout", "sign", "signup", "signin", "signout",
    "register", "registered", "verify", "verified", "verification",
    "confirm", "confirmed", "cancel", "canceled", "cancelled",
    "submit", "submitted", "approve", "approved", "approval",
    "reject", "rejected", "decline", "declined",
    "share", "shared", "sharing", "copy", "copied", "paste", "pasted",
    "cut", "undo", "redo", "select", "selected", "drag", "hover",
    "click", "clicked", "clicking", "tap", "swipe", "scroll", "scrolling",
    "zoom", "search", "searching", "filter", "filtered", "sort", "sorted",
    "export", "exported", "import", "imported", "parse", "parsed",
    "render", "rendered", "rendering", "compile", "compiled",
    "stream", "streams", "streaming", "broadcast", "record", "recording",
    "subscribe", "subscribed", "unsubscribe", "follow", "followed",
    "like", "liked", "comment", "comments", "post", "posts", "posted",
    "ping", "notify", "notification", "remind", "reminder", "invite", "invited",
    "book", "booked", "booking", "reschedule", "assign", "assigned",
    "track", "tracking", "tracked", "scan", "print", "attach", "attachment",
    "compress", "extract", "encrypt", "decrypt", "hash", "encode", "decode",
    "scale", "scaling", "optimize", "optimized", "benchmark", "profile",

    # Tech, software engineering, devops, AI/ML vocabulary
    "chat", "message", "messages", "email", "emails", "mail", "inbox", "outbox",
    "spam", "draft", "drafts", "folder", "folders", "directory", "path",
    "file", "files", "link", "links", "url", "urls", "domain", "host", "hostname",
    "website", "websites", "web", "site", "sites", "page", "pages", "landing",
    "app", "apps", "application", "mobile", "desktop", "tablet", "device", "devices",
    "browser", "tab", "tabs", "window", "server", "servers", "client", "clients",
    "cloud", "edge", "cluster", "node", "nodes", "pod", "container", "docker",
    "online", "offline", "live", "production", "staging", "sandbox", "dev",
    "development", "preview", "demo", "beta", "alpha", "canary",
    "version", "versions", "patch", "hotfix", "bug", "bugs", "bugfix",
    "issue", "issues", "ticket", "tickets", "task", "tasks", "subtask",
    "sprint", "sprints", "backlog", "roadmap", "milestone", "milestones",
    "deadline", "deadlines", "schedule", "timeline", "eta", "standup", "retro",
    "report", "reports", "summary", "overview", "detail", "details", "note", "notes",
    "slide", "slides", "deck", "pitch", "brief", "spec", "specs", "rfc",
    "doc", "docs", "document", "documents", "documentation", "readme", "wiki",
    "sheet", "sheets", "spreadsheet", "table", "tables", "row", "rows", "column",
    "chart", "charts", "graph", "graphs", "dashboard", "dashboards", "panel",
    "metric", "metrics", "analytics", "insight", "insights", "stats",
    "feedback", "survey", "poll", "review", "rating", "score", "scores",
    "user", "users", "account", "accounts", "profile", "profiles", "role", "roles",
    "customer", "customers", "member", "members", "guest", "partner", "vendor",
    "team", "teams", "squad", "crew", "lead", "leader", "manager", "director",
    "founder", "cofounder", "owner", "staff", "admin", "operator", "engineer",
    "developer", "designer", "analyst", "consultant", "intern", "freelance",
    "support", "service", "services", "helpdesk", "care",
    "sales", "marketing", "growth", "brand", "branding", "campaign", "campaigns",
    "promo", "promotion", "discount", "voucher", "coupon", "cashback", "reward",
    "checkout", "cart", "payment", "payments", "billing", "invoice", "invoices",
    "receipt", "order", "orders", "delivery", "tracking", "refund", "return",
    "stock", "inventory", "catalog", "product", "products", "item", "items",
    "price", "pricing", "quote", "budget", "cost", "fee", "margin", "revenue",
    "profit", "loss", "target", "goal", "goals", "deal", "contract", "proposal",
    "plan", "plans", "tier", "tiers", "package", "packages", "bundle", "bundles",
    "feature", "features", "benefit", "benefits", "value", "quality", "grade",
    "performance", "speed", "throughput", "latency", "uptime", "downtime", "outage",
    "memory", "storage", "disk", "bandwidth", "network", "wifi", "proxy", "vpn",
    "cache", "queue", "worker", "workers", "job", "jobs", "cron", "batch",
    "pipeline", "pipelines", "workflow", "workflows", "workspace", "workspaces",
    "project", "projects", "repo", "repos", "repository", "branch", "branches",
    "tag", "tags", "diff", "diffs", "changelog", "history", "blame",
    "log", "logs", "logging", "error", "errors", "warning", "warnings", "crash",
    "exception", "timeout", "retry", "fallback", "debug", "trace", "stack",
    "status", "state", "health", "monitor", "monitoring", "alert", "alerts",
    "database", "query", "queries", "schema", "index", "migration", "backup",
    "record", "field", "value", "type", "string", "number", "boolean", "array",
    "list", "object", "json", "yaml", "xml", "html", "css", "markdown", "script",
    "code", "coding", "codebase", "snippet", "function", "method", "class",
    "variable", "parameter", "argument", "flag", "option", "env", "dotenv",
    "token", "tokens", "key", "keys", "secret", "secrets", "password", "passcode",
    "auth", "oauth", "login", "session", "sessions", "cookie", "cookies",
    "header", "headers", "body", "payload", "request", "requests", "response",
    "endpoint", "endpoints", "route", "routes", "router", "gateway", "webhook", "webhooks",
    "load", "loads", "loaded", "loading", "balancer", "balancers",
    "region", "regions", "frame", "frames",
    "refactor", "refactored", "refactoring", "quantization", "quantized",
    "delay", "delays", "delayed", "failover", "autoscaling",
    "replica", "replicas", "shard", "sharding",
    "limiter", "throttle", "throttling", "bucket", "buckets",
    "chunk", "chunks", "buffer", "buffering",
    "socket", "port", "firewall", "ssl", "tls", "https", "http", "rest", "graphql",
    "plugin", "plugins", "extension", "addon", "module", "modules", "library",
    "framework", "engine", "runtime", "compiler", "bundler", "linter", "formatter",
    "bench", "espeak", "face", "github", "hugging",
    "kilobyte", "kilobytes", "megabyte", "megabytes", "webassembly",
    "frontend", "backend", "fullstack", "devops", "infra", "infrastructure",
    "model", "models", "weight", "weights", "checkpoint", "dataset", "datasets",
    "corpus", "train", "training", "finetune", "inference", "eval", "evaluation",
    "benchmark", "accuracy", "precision", "recall", "prompt", "prompts", "context",
    "output", "outputs", "input", "inputs", "embedding", "vector", "agent", "agents",
    "audio", "voice", "speech", "sound", "music", "podcast", "track", "clip",
    "video", "image", "images", "photo", "photos", "picture", "thumbnail",
    "screen", "screenshot", "screenshots", "banner", "cover", "poster", "avatar",
    "layout", "design", "mockup", "wireframe", "prototype", "template", "templates",
    "style", "theme", "font", "fonts", "color", "colors", "icon", "icons", "logo",
    "button", "buttons", "card", "cards", "modal", "popup", "drawer", "tooltip",
    "form", "forms", "sidebar", "navbar", "footer", "widget", "widgets",
    "component", "components", "grid", "flex", "responsive", "darkmode",
    "basic", "standard", "premium", "pro", "enterprise", "starter", "trial",
    "freemium", "unlimited", "max", "lite", "studio",
    "source", "sources", "machine", "machines", "learn", "learning", "learned",
    "complete", "completed", "completing", "toggle", "toggled", "sale",
    "tune", "tuning", "tuned", "silent", "front", "warm", "roll", "hand",
    "pop", "opt", "seller", "sellers", "shot", "shots",
    "one", "two", "three", "four", "five", "zero",
    "out", "down", "off", "up", "away",
    "splash", "lock", "locks", "locked", "unlock", "unlocked",
    "nav", "toolbar", "searchbar", "autocomplete", "autosave", "autoplay",
    "autoreply", "screenshare", "voicenote", "flashsale", "bestseller",
    "preorder", "topup", "followup", "cleanup", "scaleup", "warmup",
    "rollout", "handoff", "opensource", "realtime", "lightmode", "nightmode",
    "safemode",

    # Time, place, everyday nouns
    "today", "tomorrow", "yesterday", "tonight", "morning", "afternoon", "evening",
    "night", "weekend", "weekday", "week", "weeks", "month", "months", "year", "years",
    "time", "times", "hour", "hours", "minute", "minutes", "second", "seconds",
    "moment", "now", "later", "soon", "again", "always", "never", "sometimes",
    "often", "rarely", "ever", "here", "there", "everywhere", "somewhere", "nowhere",
    "back", "home", "house", "office", "room", "desk", "floor", "building",
    "place", "spot", "location", "address", "city", "country", "world",
    "thing", "things", "stuff", "way", "ways", "day", "days", "life", "world",
    "part", "parts", "piece", "point", "points", "case", "cases", "step", "steps",
    "side", "end", "start", "middle", "center", "bottom", "edge", "corner",
    "line", "lines", "word", "words", "text", "name", "title", "label", "subject",
    "topic", "idea", "ideas", "question", "questions", "answer", "answers",
    "problem", "problems", "solution", "solutions", "reason", "result", "results",
    "effect", "impact", "risk", "chance", "choice", "decision", "action", "event",
    "meeting", "call", "session", "workshop", "webinar", "conference", "talk",
    "trip", "flight", "hotel", "ticket", "lunch", "dinner", "breakfast", "coffee",
    "tea", "snack", "food", "drink", "party", "gift", "present", "holiday",
    "friend", "friends", "family", "people", "person", "everyone", "someone",
    "anyone", "nobody", "everything", "something", "anything", "nothing",
    "guy", "guys", "boss", "client", "partner", "colleague", "group", "community",
    "company", "startup", "agency", "business", "market", "industry", "store", "shop",
    "money", "cash", "card", "credit", "debit", "transfer", "wallet", "balance",
    "phone", "laptop", "computer", "keyboard", "mouse", "monitor", "cable", "charger",
    "battery", "camera", "speaker", "headset", "earphone", "mic", "microphone",
    "car", "bike", "train", "plane", "road", "street", "traffic", "parking",
    "weather", "rain", "sun", "heat", "cold", "wind",
    "news", "story", "article", "blog", "channel", "feed", "thread", "group",
    "game", "games", "match", "level", "stage", "round", "rank", "quest",
    "movie", "series", "episode", "season", "show", "song", "album", "playlist",
    "book", "chapter", "course", "class", "lesson", "exam", "quiz", "homework",
    "study", "research", "paper", "thesis", "journal", "degree", "campus",
    "gym", "workout", "run", "walk", "sleep", "rest", "break", "health", "checkup",
    "mind", "mood", "vibe", "vibes", "energy", "focus", "flow", "habit", "routine",
    "trust", "respect", "honesty", "effort", "skill", "skills", "talent", "experience",
    "career", "job", "salary", "bonus", "interview", "resume", "portfolio", "offer",
    "shift", "leave", "overtime", "remote", "hybrid", "onsite", "coworking",
})

EN_CODE_SWITCH_WORDS: frozenset[str] = _RAW_EN_CODE_SWITCH_WORDS - _ID_PROTECTED_WORDS

# English-only orthographic suffixes/clusters that never occur in native Indonesian
_EN_SAFE_ORTHO_RE = re.compile(
    r"(?:tion$|sion$|ough|ight$|ould$|ck$|sh$|tch$|dge$|eet|ook|ool|oom|oot|igh)"
)

# Vowel clusters common in English that require guarding against Indonesian
# prefix+root boundaries (e.g., ke-adaan, ke-amanan, se-akan, re-aksi, ko-operasi)
_EN_VOWEL_CLUSTER_RE = re.compile(r"(?:eak|ead|eam|oop)")
_ID_VOWEL_CLUSTER_PREFIXES = ("kea", "sea", "reak", "koop", "zool")
_ID_VOWEL_CLUSTER_SUFFIXES = ("an", "kan", "nya", "lah", "kah", "si", "tif", "logi")

# Indonesian affixes commonly hyphenated onto English stems (e.g., di-deploy, ke-upload, commit-nya)
_ID_HYPHEN_PREFIXES: frozenset[str] = frozenset({
    "di", "ke", "me", "ber", "ter", "pe", "se", "nge",
    "meng", "men", "mem", "meny", "peng", "pen", "pem", "peny",
})
_ID_HYPHEN_SUFFIXES: frozenset[str] = frozenset({
    "nya", "ku", "mu", "lah", "kah", "pun", "tah", "kan",
})


def is_english_word(word: str) -> bool:
    """Return True if word is an English code-switch token, never Indonesian homographs."""
    w = re.sub(r"^[^\w]+|[^\w]+$", "", word).lower()
    if not w or not w.isalpha():
        return False
    if w in _ID_PROTECTED_WORDS:
        return False
    if w in EN_CODE_SWITCH_WORDS:
        return True
    if len(w) >= 3 and _EN_SAFE_ORTHO_RE.search(w):
        return True
    if (
        len(w) >= 4
        and _EN_VOWEL_CLUSTER_RE.search(w)
        and not w.startswith(_ID_VOWEL_CLUSTER_PREFIXES)
        and not w.endswith(_ID_VOWEL_CLUSTER_SUFFIXES)
    ):
        return True
    return False


def split_id_en_affix(token: str) -> list[tuple[str, bool]]:
    """Split Indonesian-English mixed affixed tokens into (segment, is_english) pairs.

    Examples:
        commit-nya -> [("commit", True), ("nya", False)]
        ke-upload  -> [("ke", False), ("upload", True)]
        di-deploy  -> [("di", False), ("deploy", True)]
        backup-nya -> [("backup", True), ("nya", False)]
        link-nya   -> [("link", True), ("nya", False)]
        linknya    -> [("link", True), ("nya", False)]
    """
    clean = token.strip()
    if not clean:
        return []

    if "-" in clean:
        parts = [p for p in clean.split("-") if p]
        if len(parts) >= 2:
            tagged: list[tuple[str, bool]] = []
            last_idx = len(parts) - 1
            for idx, part in enumerate(parts):
                low = part.lower()
                if idx == 0 and low in _ID_HYPHEN_PREFIXES:
                    tagged.append((part, False))
                elif idx == last_idx and low in _ID_HYPHEN_SUFFIXES:
                    tagged.append((part, False))
                else:
                    tagged.append((part, is_english_word(part)))
            has_en = any(flag for _, flag in tagged)
            has_id = any(not flag for _, flag in tagged)
            if has_en and has_id:
                return tagged
            return [(clean, has_en)]

    low = clean.lower()
    if low.endswith("nya") and len(low) >= 6 and low not in _ID_PROTECTED_WORDS:
        stem = clean[:-3]
        suffix = clean[-3:]
        if len(stem) >= 3 and is_english_word(stem):
            return [(stem, True), (suffix, False)]

    return [(clean, is_english_word(clean))]
