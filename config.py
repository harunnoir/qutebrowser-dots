from pathlib import Path

# Don't load settings configured via autoconfig.yml
config.load_autoconfig(False)

# Setting default page
start_page = (config.configdir / "custom_start_page" / "index.html").as_uri()
c.url.start_pages = [start_page]
c.url.default_page = start_page
# QtWebEngine blocks navigation/search from local file:// pages unless allowed
c.content.local_content_can_access_remote_urls = True

# Fonts
c.fonts.default_family = ["JetBrainsMono Nerd Font"]
c.fonts.default_size   = "8.5pt"
c.fonts.completion.entry = '8.5pt "JetBrainsMono Nerd Font"'
c.fonts.debug_console    = '8.5pt "JetBrainsMono Nerd Font"'
c.fonts.prompts          = '8.5pt "JetBrainsMono Nerd Font"'
c.fonts.statusbar        = '8.5pt "JetBrainsMono Nerd Font"'

# Dark mode
c.colors.webpage.preferred_color_scheme = "dark"
c.colors.webpage.darkmode.policy.images = "smart"

# PRIVACY & SECURITY

# Ad/tracker blocking (host lists + Brave ABP engine)
c.content.blocking.enabled = True
c.content.blocking.method = "both"
c.content.blocking.hosts.lists = [
    "https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts",
    "https://raw.githubusercontent.com/AdAway/adaway.github.io/master/hosts.txt",
]
c.content.blocking.hosts.block_subdomains = True
c.content.blocking.adblock.lists = [
    "https://easylist.to/easylist/easylist.txt",
    "https://easylist.to/easylist/easyprivacy.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/filters.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/privacy.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/badware.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/resource-abuse.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/quick-fixes.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/annoyances.txt",
    "https://raw.githubusercontent.com/uBlockOrigin/uAssets/master/filters/unbreak.txt",
]

# Keep the block lists fresh automatically (checks daily / hourly while running)
from adblock_autoupdate import start as start_adblock_autoupdate
start_adblock_autoupdate()

# Cookies, tracking and fingerprinting
c.content.cookies.accept = "no-3rdparty"
c.content.headers.do_not_track = True
c.content.headers.referer = "same-domain"
c.content.headers.custom = {"sec-gpc": "1"}
c.content.dns_prefetch = False
c.content.hyperlink_auditing = False
c.content.canvas_reading = False
c.content.webgl = False
c.content.autoplay = False
c.content.tls.certificate_errors = "block"
c.content.webrtc_ip_handling_policy = "default-public-interface-only"
c.content.unknown_url_scheme_policy = "disallow"
c.qt.chromium.sandboxing = "enable-all"
c.qt.chromium.experimental_web_platform_features = "never"
c.downloads.prevent_mixed_content = True

# Permissions denied by default; allow only where explicitly needed below
c.content.geolocation = False
c.content.mouse_lock = False
c.content.persistent_storage = False
c.content.register_protocol_handler = False
c.content.javascript.clipboard = "none"
c.content.desktop_capture = False
c.content.media.audio_capture = False
c.content.media.video_capture = False
c.content.media.audio_video_capture = False
c.content.notifications.enabled = False

# Strip common tracking parameters from yanked URLs
c.url.yank_ignored_parameters = [
    "ref", "utm_source", "utm_medium", "utm_campaign", "utm_term",
    "utm_content", "utm_name", "fbclid", "gclid", "dclid", "gbraid",
    "wbraid", "msclkid", "mc_cid", "mc_eid", "igshid", "yclid",
    "_hsenc", "_hsmi",
]

# Downloads (qutebrowser requires the directory to exist)
downloads_dir = Path.home() / "downloads"
downloads_dir.mkdir(parents=True, exist_ok=True)
yt_dlp_dir = downloads_dir / "qutebrowser"
yt_dlp_dir.mkdir(parents=True, exist_ok=True)

# BINDINGS
config.bind(";t",       "open -t")                                                        # Open new tab
config.bind(";m",       "hint links spawn mpv --keep-open=yes {hint-url}")                # Play video via mpv
config.bind(";d",       f"hint links spawn yt-dlp {{hint-url}} -P {yt_dlp_dir}")          # Download video from youtube using yt-dlp
config.bind("<Ctrl+k>", "completion-item-focus prev", mode="command")
config.bind("<Ctrl+j>", "completion-item-focus next", mode="command")


# WEBSITES PERMISSIONS
## Javascript
config.set("content.javascript.clipboard", "access", "https://chat.openai.com/*") # In order to be able to copy answers.
config.set("content.javascript.clipboard", "access", "https://github.com/*") # In order to be able to copy code...etc
config.set("content.javascript.clipboard", "access", "https://discord.com/channels/@me/*") # In order to be able to copy code...etc

# Audio/video & desktop capture
config.set("content.desktop_capture", True, "https://discord.com/*")
config.set("content.media.audio_capture", True, "https://discord.com/*")
config.set("content.media.video_capture", True, "https://discord.com/*")
config.set("content.media.audio_video_capture", True, "https://discord.com/*")

# UI
c.scrolling.smooth = True    # Smooth scrolling for making eyes feeling better
c.statusbar.show   = "never" # Never show statusbar
c.tabs.show        = "multiple" # Show tabs only when more than one tab is open
c.scrolling.bar    = "overlay"  # Minimal overlay scrollbar (restart required)
c.content.user_stylesheets = [str(config.configdir / "themes/default/scrollbar.css")]
c.zoom.default     = "95%"
config.source("./themes/default/base16-gruvbox-material-dark-medium.config.py") # Set the theme.

## Other settings
c.downloads.location.directory = str(downloads_dir) # Change download location.


# Notifications
config.set("content.notifications.presenter", "libnotify")
config.set("content.notifications.enabled", True, "https://x.com/*")
