"""App Settings for Figl Theme."""

# Django
from django.conf import settings

# EVE Time clock display toggle
FIGL_ENABLE_EVE_TIME: bool = getattr(settings, "FIGL_ENABLE_EVE_TIME", True)

# Default links displayed in top info header
DEFAULT_FIGL_HEADER_LINKS = [
    {
        "label": "KillBoard",
        "url": "https://zkillboard.com/alliance/99009902/",
        "target": "_blank",
    },
    {
        "label": "Dotlan",
        "url": "https://evemaps.dotlan.net/alliance/Flying%20Dangerous",
        "target": "_blank",
    },
    {
        "label": "Merch Store",
        "url": "https://flying-dangerous-shop.fourthwall.com/",
        "target": "_blank",
    },
    {
        "label": "Wiki",
        "url": "https://wiki.figl.us/",
        "target": "_blank",
    },
]

FIGL_HEADER_LINKS = getattr(settings, "FIGL_HEADER_LINKS", DEFAULT_FIGL_HEADER_LINKS)

# Support / donation link
FIGL_DEV_SUPPORT_URL = getattr(
    settings, "FIGL_DEV_SUPPORT_URL", "https://ko-fi.com/biobrute"
)
FIGL_DEV_SUPPORT_TEXT = getattr(settings, "FIGL_DEV_SUPPORT_TEXT", "Support the Dev")

# Glow visual effects toggle
FIGL_GLOW_EFFECTS: bool = getattr(settings, "FIGL_GLOW_EFFECTS", True)

# Content / Authenticated background image setting
FIGL_BG_IMAGE_URL = getattr(
    settings, "FIGL_BG_IMAGE_URL", getattr(settings, "FIGL_BACKGROUND_IMAGE_URL", None)
)

# Login screen background video & image settings
FIGL_LOGIN_VIDEO_URL = getattr(settings, "FIGL_LOGIN_VIDEO_URL", None)
FIGL_LOGIN_BG_IMAGE_URL = getattr(settings, "FIGL_LOGIN_BG_IMAGE_URL", None)

# Home page (launcher) heading
FIGL_HOME_TITLE = getattr(settings, "FIGL_HOME_TITLE", "Flying Dangerous")
FIGL_HOME_TAGLINE = getattr(
    settings,
    "FIGL_HOME_TAGLINE",
    "Every FIGL auth page, grouped by what you're trying to do.",
)

# Home page (launcher) sections.
# Each section: id, name, icon (Font Awesome class), color, items.
# color is one of: teal, info, danger, warning, violet, muted.
# Each item: label, url (site path or absolute URL), description, optional perm.
# Site paths that don't resolve (app not installed) are hidden automatically.
# Items with a perm are only shown to users who have that permission.
DEFAULT_FIGL_HOME_SECTIONS = [
    {
        "id": "account",
        "name": "Account & access",
        "icon": "fa-solid fa-house",
        "color": "teal",
        "items": [
            {
                "label": "Dashboard",
                "url": "/dashboard/",
                "description": "Your characters, groups and upcoming fleets",
            },
            {
                "label": "Services",
                "url": "/services/",
                "description": "Discord, Mumble and other linked services",
            },
            {
                "label": "Groups",
                "url": "/groups/",
                "description": "Join or leave alliance groups",
            },
            {
                "label": "Secure Groups",
                "url": "/securegroups/",
                "description": "Groups with automatic eligibility checks",
            },
            {
                "label": "CharLink",
                "url": "/charlink/",
                "description": "Add a character to every app at once",
            },
        ],
    },
    {
        "id": "fleet",
        "name": "Fleet",
        "icon": "fa-solid fa-jet-fighter",
        "color": "info",
        "items": [
            {
                "label": "Fleet Operations",
                "url": "/optimer/",
                "description": "Scheduled ops and form-up times",
            },
            {
                "label": "Fleet Pings",
                "url": "/fleetpings/",
                "description": "Write and send fleet pings",
            },
            {
                "label": "Fittings and Doctrines",
                "url": "/fittings/",
                "description": "Doctrine fits to copy into the game",
            },
            {
                "label": "Fleet Activity Tracking",
                "url": "/fleet-activity-tracking/",
                "description": "Log fleets and check participation",
            },
            {
                "label": "Structure Timers",
                "url": "/structuretimers/",
                "description": "Reinforcement timers we're tracking",
            },
            {
                "label": "Sov Timers",
                "url": "https://sovtimers.winterco.org/",
                "description": "Sovereignty timers",
            },
            {
                "label": "Mumble Temp Links",
                "url": "/mumble/templinks/",
                "description": "Temporary comms links for guests",
            },
        ],
    },
    {
        "id": "intel",
        "name": "Intel",
        "icon": "fa-solid fa-crosshairs",
        "color": "danger",
        "items": [
            {
                "label": "Intel Scanner",
                "url": "/hostile/threat-scans/",
                "description": "Paste a local or d-scan for a threat read",
            },
            {
                "label": "Hostile Intel",
                "url": "/hostile/",
                "description": "Known hostiles and reports",
            },
            {
                "label": "ZKill Campaign",
                "url": "/aacampaign/",
                "description": "Kill and loss stats for a campaign",
            },
            {
                "label": "Contacts",
                "url": "/contacts/",
                "description": "Alliance standings",
            },
            {
                "label": "Time Zones",
                "url": "/timezones/",
                "description": "Clocks across members' time zones",
            },
        ],
    },
    {
        "id": "industry",
        "name": "Industry & logistics",
        "icon": "fa-solid fa-industry",
        "color": "warning",
        "items": [
            {
                "label": "Indy Hub",
                "url": "/indy_hub/",
                "description": "Industry jobs and blueprints",
            },
            {
                "label": "Loot Split",
                "url": "/indy_hub/loot-split/",
                "description": "Split fleet loot fairly",
            },
            {
                "label": "AA Reactions",
                "url": "/aareactions/",
                "description": "Reaction planning",
            },
            {
                "label": "Moon Mining",
                "url": "/moonmining/",
                "description": "Moon extractions and yields",
            },
            {
                "label": "Metenox",
                "url": "/metenox/",
                "description": "Metenox moon drills",
            },
            {
                "label": "Freight",
                "url": "/freight/",
                "description": "Courier contracts and pricing",
            },
            {
                "label": "Subsidy",
                "url": "/aasubsidy/",
                "description": "Alliance subsidy programs",
            },
        ],
    },
    {
        "id": "audit",
        "name": "Audit & finance",
        "icon": "fa-solid fa-file-lines",
        "color": "violet",
        "items": [
            {
                "label": "Character Audit",
                "url": "/audit/r/",
                "description": "Your characters' skills, assets and wallets",
            },
            {
                "label": "Corporation Audit",
                "url": "/audit/r/corp",
                "description": "Corporation-level audit",
            },
            {
                "label": "Sovereignty Dashboard",
                "url": "/audit/r/dash",
                "description": "Sov holdings at a glance",
            },
            {
                "label": "Corp Finances",
                "url": "/finances/",
                "description": "Corporation wallet and finances",
            },
            {
                "label": "Auth Reports",
                "url": "/reports/show/",
                "description": "Membership and compliance reports",
            },
            {
                "label": "Top",
                "url": "/top/",
                "description": "Top lists",
            },
        ],
    },
    {
        "id": "admin",
        "name": "Admin",
        "icon": "fa-solid fa-gear",
        "color": "muted",
        "items": [
            {
                "label": "Group Management",
                "url": "/groupmanagement/requests/",
                "description": "Approve group join and leave requests",
                "perm": "auth.group_management",
            },
            {
                "label": "Structures",
                "url": "/structures/",
                "description": "Alliance structures and their status",
            },
            {
                "label": "Workflows",
                "url": "/flows/",
                "description": "Request and approval workflows",
            },
        ],
    },
    {
        "id": "community",
        "name": "Community",
        "icon": "fa-solid fa-heart",
        "color": "teal",
        "items": [
            {
                "label": "Secret Santa",
                "url": "/secretsanta/",
                "description": "This year's gift exchange",
            },
            {
                "label": "Dens",
                "url": "/dens/",
                "description": "Mercenary dens",
            },
            {
                "label": "Wiki",
                "url": "https://wiki.figl.us/",
                "description": "Guides and alliance docs",
            },
            {
                "label": "Shop",
                "url": "https://flying-dangerous-shop.fourthwall.com/",
                "description": "Alliance merch",
            },
        ],
    },
]

FIGL_HOME_SECTIONS = getattr(settings, "FIGL_HOME_SECTIONS", DEFAULT_FIGL_HOME_SECTIONS)
