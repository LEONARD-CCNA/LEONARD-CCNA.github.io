"""Everything the site says. tools/build.py turns this into HTML.

Text is plain: it is escaped when the pages are built. `backticks` become inline code.
"""

SITE = "https://leonard-ccna.github.io"
GITHUB = "https://github.com/LEONARD-CCNA"
LINKEDIN = "https://www.linkedin.com/in/leonard-kiprotich-87664a352/"
EMAIL = "kiprotichleonard263@gmail.com"

PERSON = {
    "name": "Leonard Kiprotich",
    "headline": "I keep systems running, make sense of data, and build software people use.",
    "lede": (
        "I'm Leonard Kiprotich, a developer in Nairobi with a background in IT support, "
        "networking and data analysis. I build tools that keep small offices safe and running, "
        "and Android and web apps that are useful in Kenya."
    ),
    "status": "Open to an industrial attachment from January 2027 and to entry-level IT roles",
    "graduating": "BSc Software Development, KCA University, continuing student",
}

ABOUT = [
    "I started on the infrastructure side. Google's IT Support Professional Certificate taught me to "
    "troubleshoot hardware and administer systems, and at Cisco Networking Academy I completed the full "
    "three-course CCNA series, from building small networks to enterprise routing, security and "
    "automation. Five courses from Google's Data Analytics certificate then taught me to clean messy data, "
    "analyse it and turn it into answers.",
    "At KCA University I moved into software. In 2026 I gave myself a challenge: build and ship 20 apps in "
    "three months. It taught me to scope ruthlessly, to work with Kotlin, React Native, Next.js and "
    "Supabase, and to take an Android app through Google Play's testing process.",
    "Now I'm turning what I studied into working tools. Each one solves a real problem for an office, a shop "
    "or a student in Kenya, has its own tests, and runs them on every change.",
]

# The network map groups projects into VLANs, the way an office network separates departments.
VLANS = [
    {"id": 10, "key": "security", "name": "Security"},
    {"id": 20, "key": "networking", "name": "Networking"},
    {"id": 30, "key": "it-support", "name": "IT support"},
    {"id": 40, "key": "data", "name": "Data and ML"},
    {"id": 50, "key": "apps", "name": "Apps and web"},
]

# Courses, with the names used on the page. Projects refer to them by key.
COURSES = {
    "g-security": ("Google", "IT Support: IT Security"),
    "g-sysadmin": ("Google", "IT Support: System Administration and IT Infrastructure Services"),
    "g-os": ("Google", "IT Support: Operating Systems"),
    "g-networking": ("Google", "IT Support: Computer Networking"),
    "c-itn": ("Cisco", "CCNA: Introduction to Networks"),
    "c-srwe": ("Cisco", "CCNA: Switching, Routing and Wireless Essentials"),
    "c-ensa": ("Cisco", "CCNA: Enterprise Networking, Security and Automation"),
    "c-defense": ("Cisco", "Network Defense"),
    "c-datasci": ("Cisco", "Introduction to Data Science"),
    "k-java": ("KCA University", "Advanced Java"),
    "k-ase": ("KCA University", "Advanced Software Engineering"),
    "k-testing": ("KCA University", "Software Testing"),
    "k-netprog": ("KCA University", "Network Programming"),
    "k-ai": ("KCA University", "Artificial Intelligence Programming"),
    "k-aap": ("KCA University", "Advanced Application Programming"),
    "k-dist": ("KCA University", "Distributed Systems"),
}

PROJECTS = [
    {
        "slug": "logsentry",
        "repo": "logsentry",
        "name": "LogSentry",
        "title": "An intrusion detector for server logs",
        "vlan": 10,
        "year": 2026,
        "team": "Solo",
        "kind": "Security tool",
        "oneliner": "Reads a Linux server's logs and reports who is attacking it, mapped to MITRE ATT&CK.",
        "summary": (
            "A command-line tool that reads a Linux server's SSH, firewall and web server logs and reports who "
            "is attacking it. It finds brute force, logins that succeed after a brute force, port scans, SQL "
            "injection and other web attacks, and sudo abuse. Each alert carries its MITRE ATT&CK technique and "
            "the exact log lines behind it."
        ),
        "why": (
            "Small servers get attacked all night, and the evidence sits in log files nobody reads. A full SIEM "
            "is too much for a small office. LogSentry is a small, readable detector that turns a night of logs "
            "into a short list of incidents, ranked by how worried you should be."
        ),
        "proof": "48 tests, CI on every push",
        "tests": 48,
        "ci": True,
        "stack": ["Python standard library", "pytest", "GitHub Actions"],
        "features": [
            "Groups events from one source into incidents, so five failed logins in a minute raise an alert while five spread over a day don't. Guessing shared out between many addresses is caught too.",
            "Flags the most dangerous case on its own: a login that succeeds after a brute force, which means an account should be treated as compromised.",
            "Writes a self-contained HTML report that escapes every log field, because log lines are written by the attacker.",
            "Exits with status 2 on a critical alert, so it can run from cron and wake someone up.",
        ],
        "how": [
            ("Parse", "Each log line becomes an event with a time, a kind, a source address and the original line. URL-encoded web requests are decoded first, so `%27%20OR%201=1` is seen as `' OR 1=1`."),
            ("Group", "Events are grouped by source and split into incidents wherever there's a long gap, then each rule decides whether an incident is an attack."),
            ("Report", "Results go to the terminal, JSON or HTML. The HTML report carries a Content Security Policy, so a request for `/search?q=<script>` shows up as text, not running code."),
        ],
        "sample": (
            "$ logsentry samples --year 2026 --html report.html\n"
            "LogSentry scanned 3 file(s), 617 events.\n"
            "1 critical, 5 high, 4 medium, 2 low\n"
            "\n"
            "[CRITICAL] Successful login after brute force: 198.51.100.77  (T1078)\n"
            "    198.51.100.77 logged in as 'deploy' (password) after 8 failures.\n"
            "    > auth.log:67  sshd[63270]: Accepted password for deploy from 198.51.100.77\n"
            "\n"
            "[HIGH] SSH brute force: 203.0.113.45  (T1110.001)\n"
            "    46 failed SSH logins in 3 minutes against 2 accounts: admin, root"
        ),
        "image": "logsentry",
        "image_alt": "LogSentry's HTML report: a summary of alerts by severity, then each incident with its MITRE ATT&CK technique and log lines.",
        "practised": [
            ("g-security", "authentication attacks, least privilege (sudo), reading logs"),
            ("g-sysadmin", "where Linux keeps its logs, log rotation, cron"),
            ("c-defense", "firewall logs, port scans, security monitoring and alert severity"),
            ("c-itn", "TCP ports and services, IPv4 and IPv6 addresses"),
            ("k-testing", "unit tests for every rule, a sample data set with known answers, CI"),
        ],
        "limits": [
            "It reads logs after the fact and doesn't block anything; pair it with a tool like fail2ban for that.",
            "Web attack detection uses patterns, so an unusually encoded payload can get past it. A clean report means nothing obvious, not nothing happened.",
            "Time zones aren't converted, so use logs from one server at a time.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/logsentry"), ("See a sample report", SITE + "/logsentry/sample-report.html")],
    },
    {
        "slug": "lan-inventory",
        "repo": "lan-inventory",
        "name": "lan-inventory",
        "title": "A network inventory and change tracker",
        "vlan": 20,
        "year": 2026,
        "team": "Solo",
        "kind": "Network tool",
        "oneliner": "Lists every device on an office network, the services it runs and the risky ones, and what changed since the last scan.",
        "summary": (
            "Answers the first questions anyone looking after an office network has to answer: what devices are "
            "on it, what each one runs, and which services shouldn't be there. Run it again next week and it "
            "shows what changed, such as a new device someone plugged in or a database port that opened."
        ),
        "why": (
            "You can't secure a network you haven't written down. Most small offices have no list of what's "
            "plugged in, so a forgotten Telnet switch or an open database goes unnoticed for years. "
            "lan-inventory makes that list in a minute, without admin rights, and keeps it up to date."
        ),
        "proof": "39 tests against real servers, CI on every push",
        "tests": 39,
        "ci": True,
        "stack": ["Python", "asyncio", "sockets", "GitHub Actions"],
        "features": [
            "Finds devices with plain TCP connections, no admin rights needed. A refused connection still proves a device is there, and the ARP table catches devices whose firewall drops everything.",
            "Reads service greetings to spot SSH on unusual ports, and flags Telnet, open databases, VNC and Remote Desktop with advice on fixing each one.",
            "Compares two scans and lists new devices, opened and closed ports, and devices that only changed address.",
            "Refuses public addresses and oversized ranges by default, so it can't be pointed at someone else's network by mistake.",
        ],
        "how": [
            ("Scan", "The target range is expanded and checked, then TCP probes run concurrently with `asyncio`, limited by a semaphore so a small office router isn't flooded."),
            ("Identify", "The ARP table gives MAC addresses and vendors for the local segment, and service greetings identify what's listening."),
            ("Judge and compare", "Risk rules turn open ports into findings, and the comparison with the last scan becomes a list of changes. Hostnames and banners come from the devices, so the HTML report escapes them."),
        ],
        "sample": (
            "$ lan-inventory scan 192.168.10.0/24 --json week2.json --html report.html\n"
            "192.168.10.0/24: 10 device(s) found, 27 open service(s), 29 port(s) checked per address.\n"
            "\n"
            "Changes since the last scan:\n"
            "  [NEW] device 192.168.10.150 (raspberrypi.office.lan) B8:27:EB:4D:12:9A\n"
            "  [OPENED] 192.168.10.30 (dev-vm.office.lan) port 27017 MongoDB\n"
            "  [CLOSED] 192.168.10.2 (core-switch.office.lan) port 23 Telnet\n"
            "\n"
            "[HIGH] MySQL is reachable on 192.168.10.30 (dev-vm.office.lan)\n"
            "    A database open to the whole LAN is a common source of leaks."
        ),
        "image": "lan-inventory",
        "image_alt": "lan-inventory's HTML report: devices found, open services, risky findings and changes since the last scan.",
        "practised": [
            ("c-itn", "IPv4 subnets and CIDR, the TCP handshake (a refused connection is an RST), ARP and MAC addresses"),
            ("c-srwe", "why ARP only sees the local segment, managing switches over SSH instead of Telnet"),
            ("c-ensa", "securing device management, documenting the network"),
            ("g-networking", "ports and services, DNS and reverse DNS"),
            ("c-defense", "finding exposed services and reducing the attack surface"),
            ("k-netprog", "sockets and concurrent connections with asyncio"),
        ],
        "limits": [
            "TCP only: UDP services such as DNS, SNMP and DHCP aren't checked.",
            "MAC addresses and vendors are only available on the scanner's own segment, because ARP doesn't cross routers.",
            "It identifies services by port and greeting, not deep fingerprinting like Nmap. It's a quick, safe inventory, not a penetration test.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/lan-inventory"), ("See an example report", SITE + "/lan-inventory/sample-report.html")],
    },
    {
        "slug": "ios-config-toolkit",
        "repo": "ios-config-toolkit",
        "name": "ios-config-toolkit",
        "title": "Hardened Cisco configs from one file",
        "vlan": 20,
        "year": 2026,
        "team": "Solo",
        "kind": "Network automation",
        "oneliner": "Describe a campus network once in YAML and get a hardened config for every Cisco router and switch, plus an auditor for old ones.",
        "summary": (
            "Describe a campus network once in YAML, with its VLANs, switches, routers and links, and get a "
            "complete configuration for every Cisco device in it. The same tool audits configs that already "
            "exist and says what is unsafe in each, with the line number and the fix."
        ),
        "why": (
            "Configuring switches by hand is slow and inconsistent: one switch gets port security, the next one "
            "doesn't, and nobody notices Telnet is still on. Generating every config from one checked file means "
            "the whole network follows the same baseline, and auditing the old configs shows what needs fixing."
        ),
        "proof": "Every generated config scores 100 on its own audit; 44 tests",
        "tests": 44,
        "ci": True,
        "stack": ["Python", "Jinja2", "YAML", "Cisco IOS", "GitHub Actions"],
        "features": [
            "Generates VLANs, trunks with a dedicated native VLAN, port security, router-on-a-stick, DHCP, OSPF, ACLs between VLANs, NAT and SSH-only management from Jinja2 templates.",
            "Checks the site file before building: overlapping subnets, gateways outside their subnet, a port used twice, duplicate OSPF router IDs, unreachable default routes.",
            "Passwords never live in the site file. They come from the environment, or placeholders are written for you to fill in.",
            "Audits existing configs against the same baseline. Two deliberately weak legacy configs score 0.",
        ],
        "how": [
            ("Check", "The YAML site file is validated as a whole network: addressing, links, VLAN membership and routing all have to agree before anything is built."),
            ("Build", "Jinja2 templates turn each device into a full IOS configuration, ready to paste into a router, a switch or Packet Tracer."),
            ("Audit", "Every generated config is audited as it's written, so the build itself proves the result meets the baseline."),
        ],
        "sample": (
            "$ ios-toolkit check examples/campus.yaml\n"
            "$ ios-toolkit build examples/campus.yaml --out configs/ --placeholders\n"
            "Wrote configs/R1.txt  (audit 100/100)\n"
            "Wrote configs/R2.txt  (audit 100/100)\n"
            "Wrote configs/DIST-SW1.txt  (audit 100/100)\n"
            "Wrote configs/ACC-SW1.txt  (audit 100/100)\n"
            "\n"
            "$ ios-toolkit audit examples/legacy/*.txt --html audit.html"
        ),
        "image": "ios-config-toolkit",
        "image_alt": "The audit report for two legacy Cisco configs, listing each unsafe setting with its line number and the fix.",
        "practised": [
            ("c-itn", "subnetting, wildcard masks, device basics, SSH configuration"),
            ("c-srwe", "VLANs, trunks, the native VLAN, router-on-a-stick, DHCPv4, port security, PortFast and BPDU Guard"),
            ("c-ensa", "single-area OSPF, ACLs, NAT, configuration management with templates"),
            ("c-defense", "device hardening, management plane security, SNMP and logging"),
            ("k-testing", "validation tests and a generate-then-audit property test"),
        ],
        "limits": [
            "IPv4 only, single-area OSPF, and Layer 2 access switches with routing on routers. Multilayer switching isn't generated yet.",
            "The auditor reads configs as text. It doesn't log in to devices or check that a running network matches the plan.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/ios-config-toolkit"), ("See a sample audit", SITE + "/ios-config-toolkit/sample-audit.html")],
    },
    {
        "slug": "endpoint-health",
        "repo": "endpoint-health",
        "name": "endpoint-health",
        "title": "A health and security check for every PC in an office",
        "vlan": 30,
        "year": 2026,
        "team": "Solo",
        "kind": "IT support tool",
        "oneliner": "Checks Windows and Linux machines for the problems IT support gets called about, and combines them into one office report.",
        "summary": (
            "Checks a Windows or Linux machine for the problems IT support gets called about and the security "
            "gaps to close first: a full disk, missing updates, a firewall that's off, old antivirus definitions, "
            "an unencrypted laptop, Telnet-era remote access, too many admins. Every finding says how to fix it. "
            "Run it on each machine and it combines them into one office-wide report, or run it later to see what changed."
        ),
        "why": (
            "In a small office, IT support usually finds out a disk is full or a laptop is unencrypted when "
            "something has already gone wrong. endpoint-health checks every machine the same way, every day, "
            "and puts the riskiest machines at the top of one report."
        ),
        "proof": "95 tests, and CI runs it for real on Ubuntu and Windows Server",
        "tests": 95,
        "ci": True,
        "stack": ["Python", "PowerShell", "GitHub Actions"],
        "features": [
            "A PowerShell collector reads Defender, BitLocker, firewall profiles, updates, RDP and SMBv1 on Windows. The Linux collector reads /proc, apt or dnf, ufw, LUKS and sshd_config the way sshd itself does.",
            "Anything it can't read without admin rights is reported as unknown, with how to include it, never guessed.",
            "Each finding comes with the fix for that operating system.",
            "The fleet report ranks machines by risk and lists the most common problems across the office.",
        ],
        "how": [
            ("Collect", "Collectors gather facts and nothing else. On Windows, one PowerShell run prints JSON, and each block is wrapped on its own, so one that needs admin rights fails alone."),
            ("Normalise", "Facts have the same shape on both systems. A missing value means couldn't read, never no."),
            ("Check", "Checks compare facts with limits you can change in a small file, and write findings with fixes. Keeping these apart is what makes the fleet report possible and lets every check be tested without a real machine."),
        ],
        "sample": (
            "$ endpoint-health check\n"
            "fileserver  Ubuntu 22.04.4 LTS\n"
            "At risk\n"
            "\n"
            "FAIL    UPD-01  Pending updates\n"
            "                14 security updates waiting, 31 in total.\n"
            "                Fix: Install them with 'sudo apt update && sudo apt upgrade'.\n"
            "FAIL    SSH-01  SSH root login\n"
            "                PermitRootLogin is yes, so root can log in over SSH directly.\n"
            "WARN    STG-01  Free space on /srv\n"
            "                224 GB free of 1863 GB (12%)."
        ),
        "image": "endpoint-health",
        "image_alt": "The office-wide report from endpoint-health: machines ranked by risk, and the most common problems across the office.",
        "practised": [
            ("g-os", "Windows and Linux internals: /proc, the registry, services, package managers"),
            ("g-sysadmin", "scheduled tasks, local admin rights, checking a fleet of machines from one place"),
            ("g-security", "firewalls, disk encryption, antivirus, least privilege, patching"),
            ("c-defense", "hardening endpoints, attack surface (RDP, SMBv1, SSH), trustworthy logs and clocks"),
            ("k-testing", "test doubles for the operating system, boundary tests for every limit, CI on two operating systems"),
        ],
        "limits": [
            "Windows and Linux only; macOS isn't supported yet.",
            "On Windows it reports when updates were last installed, not how many are waiting, because counting them means asking Windows Update online.",
            "It reports problems and how to fix them; it doesn't fix anything itself.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/endpoint-health"), ("See an example office report", SITE + "/endpoint-health/fleet-report.html")],
    },
    {
        "slug": "onboard-offboard",
        "repo": "onboard-offboard",
        "name": "onboard-offboard",
        "title": "Staff accounts that follow the HR list",
        "vlan": 30,
        "year": 2026,
        "team": "Solo",
        "kind": "IT support tool",
        "oneliner": "Creates, changes and removes staff accounts from HR's staff list, on Linux or Active Directory, and logs every step.",
        "summary": (
            "Reads the staff list HR already exports and a short access policy, then works out who has started, "
            "who has changed role and who has left. New starters get an account and the right groups, people who "
            "move lose their old access, and leavers are locked out, their sessions ended and their home folder "
            "archived. It works on Linux accounts directly and writes a reviewed PowerShell script for Active Directory."
        ),
        "why": (
            "Joiners and leavers are where small offices get hurt. Someone who left months ago still has VPN "
            "access, a new starter waits two days for a login, and a person who changed department keeps "
            "everything they ever had. Here HR's list is the input, the policy decides access, and every step is logged."
        ),
        "proof": "65 tests; CI manages real accounts over four simulated days",
        "tests": 65,
        "ci": True,
        "stack": ["Python", "PowerShell", "Active Directory", "Linux"],
        "features": [
            "It refuses rather than guesses: a cut-off staff list, an unknown department, a new admin grant or a deletion all stop the run until a person approves. An account is only deleted once that person's files are safely archived.",
            "Commands run without a shell and names are checked first, so a staff name can't inject a command.",
            "Passwords never appear in a plan, report or log. New starters get a temporary password they must change at first login.",
            "For Active Directory it writes a PowerShell script that lists every step and changes nothing until it's run with -Apply.",
        ],
        "how": [
            ("Compare", "The staff list is compared with the accounts that exist, and each person is sorted into starter, mover, leaver or unchanged."),
            ("Plan", "The access policy turns each change into concrete steps: create, add to group, remove from group, lock, end sessions, archive."),
            ("Apply", "Steps run one by one and each is logged. Planning is kept apart from doing, so the plan can be reviewed and tested."),
        ],
        "sample": (
            "$ staffctl check staff.csv --policy policy.toml\n"
            "$ sudo staffctl plan staff.csv --policy policy.toml --linux\n"
            "$ sudo staffctl apply staff.csv --policy policy.toml --yes\n"
            "\n"
            "$ staffctl script staff.csv --policy policy.toml --state directory.json --out changes.ps1\n"
            "PS> .\\changes.ps1           # lists every step, changes nothing\n"
            "PS> .\\changes.ps1 -Apply    # makes the changes and logs each step"
        ),
        "image": "onboard-offboard",
        "image_alt": "An onboarding plan: starters, movers and leavers, with every account change listed for review.",
        "practised": [
            ("g-sysadmin", "user and group management, directory services, onboarding and offboarding"),
            ("g-security", "least privilege, removing access on the day someone leaves, audit trails"),
            ("g-os", "/etc/passwd, /etc/shadow, /etc/group, useradd and chage"),
            ("c-defense", "access control, privileged accounts, logging changes"),
            ("k-testing", "planning separated from doing so it can be tested; end-to-end tests on a real system"),
        ],
        "limits": [
            "Linux local accounts and Active Directory only. Microsoft 365 licences and mailboxes aren't handled.",
            "The AD script has been checked with PowerShell's parser and its preview mode, but not run against a real domain controller in CI.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/onboard-offboard"), ("See an example plan", SITE + "/onboard-offboard/sample-plan.html")],
    },
    {
        "slug": "snapback",
        "repo": "snapback",
        "name": "snapback",
        "title": "Encrypted backups you can prove will restore",
        "vlan": 30,
        "year": 2026,
        "team": "Solo",
        "kind": "IT support tool",
        "oneliner": "Encrypted, deduplicated backups for Windows and Linux, with checked restores and recovery from ransomware.",
        "summary": (
            "Backs up an office's file share and laptops to a USB drive, second disk or network share. Every "
            "backup is a full snapshot, but only changed data is stored, and everything is encrypted before it's "
            "written. A retention policy keeps 7 daily, 4 weekly and 6 monthly copies, and a report flags any "
            "machine that has stopped backing up."
        ),
        "why": (
            "Most small offices find out whether their backups work on the day they need them. The external disk "
            "turns out to be weeks old, or ransomware has already encrypted its only copy. snapback makes copies "
            "cheap, keeps old versions so you can go back to before the problem started, and checks they can really be restored."
        ),
        "proof": "73 tests; CI restores from simulated ransomware on Ubuntu and Windows",
        "tests": 73,
        "ci": True,
        "stack": ["Python", "AES-256-GCM", "Windows and Linux"],
        "features": [
            "Data is cut into chunks named by a keyed hash, so a file stored twice costs nothing and a stolen backup drive reveals nothing.",
            "Restores are checked against the checksum taken at backup time and never write outside the target, even from a tampered snapshot.",
            "One folder can be put back in place after ransomware, from the last snapshot before the attack, and one file can be found across every backup.",
            "Nothing is half-written: an interrupted backup leaves the repository exactly as it was.",
        ],
        "how": [
            ("Chunk", "Files are cut into chunks of up to 1 MiB, each named by an HMAC-SHA256 of its contents, so a chunk already stored is never stored twice."),
            ("Encrypt", "A random master key, unlocked by the passphrase through scrypt, encrypts every chunk with AES-256-GCM and binds it to its name, so any change to the backup is detected."),
            ("Verify", "`snapback check` reads back every chunk or a sample, and the report shows the last check, stale machines and skipped files."),
        ],
        "sample": (
            "$ snapback init -r /mnt/backup-disk/office\n"
            "$ snapback backup -r /mnt/backup-disk/office /srv/share\n"
            "$ snapback snapshots -r /mnt/backup-disk/office\n"
            "$ snapback restore -r /mnt/backup-disk/office latest --target /tmp/restored\n"
            "$ snapback check -r /mnt/backup-disk/office --read-data\n"
            "$ snapback report -r /mnt/backup-disk/office --html report.html"
        ),
        "image": "snapback",
        "image_alt": "snapback's backup report: status for each machine, how much is stored, and the snapshots kept by the retention policy.",
        "practised": [
            ("g-sysadmin", "backup and recovery planning, the 3-2-1 rule, scheduled tasks, testing restores"),
            ("g-security", "AES, HMAC and password hashing (scrypt), protecting data at rest"),
            ("g-os", "file systems, permissions, links and junctions on Linux and Windows"),
            ("c-defense", "cryptography, data integrity and recovering from ransomware"),
            ("k-testing", "unit tests plus end-to-end runs on real Windows and Linux machines"),
        ],
        "limits": [
            "Files open in another program on Windows, like an Outlook mailbox, may be skipped, because there's no Volume Shadow Copy support.",
            "Windows permissions and Linux owners aren't saved; contents, folders, timestamps and basic permissions are.",
            "The repository has to be a folder. For an off-site copy, sync that folder, which is already encrypted.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/snapback"), ("See an example report", SITE + "/snapback/sample-report.html")],
    },
    {
        "slug": "hardaudit",
        "repo": "hardaudit",
        "name": "hardaudit",
        "title": "A Linux hardening audit that writes its own fix script",
        "vlan": 10,
        "year": 2026,
        "team": "Solo",
        "kind": "Security tool",
        "oneliner": "Checks how well a Linux server is locked down, with evidence for every finding and a reviewed script that fixes what's safe to fix.",
        "summary": (
            "Runs 56 checks across SSH, accounts and passwords, file permissions, kernel and network settings, mounts, "
            "services, logging, the firewall and updates. Every finding says what it found, the exact file and line, why "
            "it matters and how to fix it, and the result is a score weighted by severity. Then it writes a fix script to "
            "read before running: it previews by default, backs up every file with --apply, and never touches anything "
            "that could lock you out."
        ),
        "why": (
            "Most servers are set up once and never looked at again. They keep the defaults: root can log in over SSH, "
            "the kernel accepts ICMP redirects, there's no firewall, logs vanish at reboot. Hardening benchmarks list "
            "hundreds of settings, and checking one against a server by hand takes a day. hardaudit does it in seconds "
            "and fixes the safe ones the same way every time."
        ),
        "proof": "77 tests; CI audits, fixes and re-audits a real Ubuntu machine and three distributions",
        "tests": 77,
        "ci": True,
        "stack": ["Python", "Bash", "Linux"],
        "features": [
            "Reads SSH settings the way sshd does: the first value wins and included files count where they're included, so it can name the cloud-init file that turns password logins back on.",
            "Checks every kernel setting twice, as it is now and as it will be after a reboot, following systemd-sysctl's file order.",
            "The fix script previews by default, backs up every file it touches, never follows a symbolic link, and checks SSH changes with sshd -t before keeping them.",
            "Audits a mounted disk image or container with --root, and compares two runs to show what got weaker since last time.",
            "Built for big machines: on GitHub's runner it fixed 770,332 files and folders anyone could change in under a minute.",
        ],
        "how": [
            ("Read", "Every path is read inside the system being audited, the running machine or one under --root, and links can't lead out of it."),
            ("Check", "56 checks report status, evidence and fixes. Fixes are plain data, like `chmod o-w /etc/crontab`, never actions."),
            ("Fix", "The fixes become one bash script. CI runs it on a real Ubuntu machine, proves SSH logins still work, and audits again: every fix it claimed must now pass."),
        ],
        "sample": (
            "$ sudo hardaudit scan --fix-script fix.sh\n"
            "Score 29/100: 14 passed, 40 failed (8 high, 17 medium, 15 low), 0 unknown, 2 skipped.\n"
            "\n"
            "  FAIL    SSH-02  SSH passwords are turned off [medium]\n"
            "                  > /etc/ssh/sshd_config.d/50-cloud-init.conf:1  PasswordAuthentication yes\n"
            "  FAIL    KRN-02  This machine doesn't route traffic [medium]\n"
            "                  > /etc/sysctl.conf:2  net.ipv4.ip_forward = 1\n"
            "\n"
            "$ sudo bash fix.sh            # shows what it would change\n"
            "$ sudo bash fix.sh --apply    # backs up, then changes\n"
            "$ hardaudit diff before.json after.json\n"
            "duka-web-01: score 29 -> 62 (+33)"
        ),
        "image": "hardaudit",
        "image_alt": "hardaudit's report for an example web server: a score of 29 out of 100, failures by area, and the first SSH finding with the line that causes it.",
        "practised": [
            ("g-security", "hardening, least privilege, password policy and lockout through PAM, firewalls, auditing"),
            ("g-os", "Linux permissions, SUID and sticky bits, users, groups and /etc/shadow, mount options, kernel parameters"),
            ("g-sysadmin", "systemd services, scheduled jobs, logging, automatic updates, scripting changes safely"),
            ("c-defense", "host hardening, reducing the attack surface, firewalls, logging and monitoring"),
            ("c-itn", "ICMP redirects, IP forwarding and routing, TCP SYN, ports and services"),
            ("k-testing", "example systems with known answers, apply-and-reaudit tests, CI on a real machine and three distributions"),
        ],
        "limits": [
            "It follows common hardening guidance, including the CIS Benchmarks, but a pass doesn't mean CIS compliance.",
            "Debian, Ubuntu and the Red Hat family are covered fully; service checks assume systemd.",
            "It reads settings rather than trying to break in, so it belongs alongside a vulnerability scanner, not instead of one.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/hardaudit"), ("See an example report", SITE + "/hardaudit/sample-report.html")],
    },
    {
        "slug": "helpdesk",
        "repo": "helpdesk",
        "name": "HelpDesk",
        "title": "IT tickets for a small office, timed in working hours",
        "vlan": 30,
        "year": 2026,
        "team": "Solo",
        "kind": "Web app",
        "oneliner": "A help desk where staff raise problems and IT works a queue against service targets that count only working hours.",
        "summary": (
            "Staff raise tickets and follow the conversation; they only ever see their own. IT agents work a dashboard of "
            "what needs attention, reply, add internal notes the requester never sees, assign, and change priority. Admins "
            "manage accounts. Every ticket has a time-to-resolve bar, and its deadline counts only the office's working "
            "hours, stopping while the ticket waits on the requester. Java 21 servlets on embedded Tomcat, with MySQL."
        ),
        "why": (
            "Small offices run IT support from WhatsApp messages and memory, so requests get lost and nobody can say how long "
            "fixes take. A ticket queue fixes that, but only if its deadlines are fair: a problem reported at 16:30 on a "
            "Friday isn't four hours overdue by Friday night. HelpDesk times everything in working hours, like a real "
            "service desk."
        ),
        "proof": "78 tests, run in CI on H2 and again on MySQL 8.4, plus a Docker Compose smoke test",
        "tests": 78,
        "ci": True,
        "stack": ["Java", "Jakarta Servlets", "Tomcat", "MySQL", "Docker"],
        "features": [
            "Deadlines in working hours: evenings, weekends and Kenya's public holidays don't count, and the clock stops while a ticket waits on the requester.",
            "Staff see only their own tickets; asking for someone else's gets the same \"not found\" as a ticket that doesn't exist.",
            "PBKDF2 passwords, account lockout, CSRF tokens, a new session at login, and pages that escape every value by default.",
            "Two agents editing one ticket: the second is told and shown the latest, instead of silently overwriting the first.",
        ],
        "how": [
            ("Request", "Three filters run first, adding security headers, checking the CSRF token and loading the logged-in account fresh."),
            ("Rules", "Plain servlets call two services that hold every rule about who may do what, using JDBC with prepared statements."),
            ("Time", "The services take a clock, so tests move time forward to check deadlines, pauses and tickets closing themselves."),
        ],
        "sample": (
            "$ docker compose up --build\n"
            "INFO: Applied migration V1__schema.sql\n"
            "INFO: Demo office ready: 26 tickets\n"
            "INFO: HelpDesk is running on port 8080\n"
            "\n"
            "HD-15  QuickBooks closes when I open the March bank reconciliation\n"
            "       Urgent  Open  Otieno Ochieng  Overdue by 1 day 2 h\n"
            "HD-19  Emails to KRA iTax support bounce back\n"
            "       High    Open  Otieno Ochieng  20 min left"
        ),
        "image": "helpdesk",
        "image_alt": "A HelpDesk ticket as IT sees it: the requester's message, IT's reply, an internal note only IT can see, and a red bar showing it's a day overdue.",
        "practised": [
            ("k-java", "servlets, filters, sessions, and JDBC with prepared statements and transactions"),
            ("k-ase", "layers with one job each, a status workflow, optimistic locking, schema migrations"),
            ("k-testing", "unit, database and end-to-end HTTP tests, run on two databases, with a clock tests can move"),
            ("g-security", "password storage, lockout, least privilege, CSRF, XSS and injection defences"),
            ("g-sysadmin", "how an IT team triages, assigns and tracks work against service targets"),
        ],
        "limits": [
            "No email notifications or attachments yet; people check the site for replies.",
            "The login lockout lives in memory on one server, so a restart clears it.",
            "Kenya's fixed holidays and Easter are worked out, but Idd-ul-Fitr and days declared by the government need adding each year.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/helpdesk"), ("Click through the demo", SITE + "/helpdesk/demo/")],
    },
    {
        "slug": "upcheck",
        "repo": "upcheck",
        "name": "upcheck",
        "title": "Uptime monitoring with alerts and a public status page",
        "vlan": 20,
        "year": 2026,
        "team": "Solo",
        "kind": "Web app",
        "oneliner": "Checks a business's websites, ports and DNS every minute, alerts when one goes down, and shows customers a status page.",
        "summary": (
            "upcheck checks websites, ports and DNS records every minute. A website check looks at the status code, text on "
            "the page, response time and days left on the TLS certificate. After two failures in a row it alerts Slack, "
            "Discord or any webhook, reminds you while it lasts if you want, and again when the service recovers. Customers get a public status page with 90 days of "
            "uptime bars and recent incidents. Node.js with no web framework, and MongoDB."
        ),
        "why": (
            "Small businesses usually find out their site is down when a customer phones. A monitor that checks every "
            "minute and posts to the team's chat turns that into a five-minute fix. A status page saves the same call on "
            "the customers' side. It also needs to avoid false alarms, so one slow answer never wakes anyone up."
        ),
        "proof": "66 tests, run in CI on Node 22 and 24 and again against MongoDB 8.0, plus a Docker Compose smoke test",
        "tests": 66,
        "ci": True,
        "stack": ["Node.js", "MongoDB", "Docker"],
        "features": [
            "HTTP, TCP and DNS checks, with expected status codes, required page text and certificate expiry warnings.",
            "An outage is confirmed after failed checks in a row, but counted from the first failure, so downtime figures are real.",
            "Maintenance windows, one-off or weekly, that silence alerts and don't count against uptime.",
            "scrypt password, signed sessions, CSRF tokens, escaping by default and a strict Content-Security-Policy.",
        ],
        "how": [
            ("Checks", "A scheduler runs each monitor on its interval, spread out with jitter and capped at a few at once."),
            ("State", "A pure function turns each result into the new status, the alerts to send and the incident to open or close."),
            ("Storage", "Raw checks are kept 14 days by a TTL index; daily roll-ups updated with atomic $inc keep the long history."),
        ],
        "sample": (
            "$ npm run demo\n"
            "Loading 90 days of demo history...\n"
            "upcheck demo: http://localhost:3000\n"
            "\n"
            "Down  Supplier ordering portal  HTTP 503, expected 200-399\n"
            "Slow  Customer portal           1410 ms\n"
            "Up    Online shop               217 ms   99.92% over 30 days"
        ),
        "image": "upcheck",
        "image_alt": "The upcheck monitors page: eight monitors with status, a sparkline of the last hour, uptime and certificate days, with the supplier portal down and tinted red.",
        "practised": [
            ("k-netprog", "HTTP, TCP and DNS clients on Node's sockets, timeouts, redirects and TLS certificates"),
            ("c-itn", "what refused, timed-out and unresolved connections look like at each layer"),
            ("g-networking", "troubleshooting a service from outside: DNS first, then the port, then the application"),
            ("g-security", "password hashing, signed sessions, CSRF, output escaping and HMAC-signed webhooks"),
            ("k-testing", "a pure state machine tested without timers, and one contract test run against two stores"),
        ],
        "limits": [
            "One admin account, with no separate users or roles.",
            "Checks run from one place, so if upcheck's own connection drops, everything looks down.",
            "Alerts are webhooks only; there's no email or SMS.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/upcheck"), ("Click through the demo", SITE + "/upcheck/")],
    },
    {
        "slug": "mpesa-analyser",
        "repo": "mpesa-analyser",
        "name": "mpesa-analyser",
        "title": "Where your M-Pesa money went, read from the statement",
        "vlan": 40,
        "year": 2026,
        "team": "Solo",
        "kind": "Data tool",
        "oneliner": "Reads an M-Pesa statement PDF on your own computer and reports income, spending, charges and Fuliza month by month.",
        "summary": (
            "A command-line tool and Python library that reads the full M-Pesa statement PDF, sorts every transaction by "
            "type and category, and writes a one-file HTML report: income against spending each month, spending by "
            "category, regular payments, M-Pesa charges, Fuliza, the daily balance and who money goes to. It exports to "
            "CSV and Excel, and every row is checked against the running balance."
        ),
        "why": (
            "Most Kenyans' money moves through M-Pesa, but the statement is a long PDF of receipts that says nothing about "
            "where the money went. Spending apps want access to your account. This answers the same questions from the "
            "statement alone, on your own computer, so nothing private leaves it."
        ),
        "proof": "62 tests on Python 3.11 to 3.13, on Linux and Windows, checked against statements generated from a known story",
        "tests": 62,
        "ci": True,
        "stack": ["Python", "pandas", "pdfplumber"],
        "features": [
            "Reads both statement layouts by character position, so wrapped cells, negative withdrawals and run-together headers don't break it.",
            "Checks every row: the previous balance, plus money in, minus money out, must equal the balance shown.",
            "Leaves Fuliza, savings transfers and reversed payments out of income and spending, and ties each charge to what it was for.",
            "Editable category rules in TOML, CSV and Excel export, and a report with names hidden for sharing.",
        ],
        "how": [
            ("Read", "pdfplumber gives the characters; the parser drops watermarks, finds the columns from the header and joins wrapped rows."),
            ("Sort", "The wording of each line gives its type, and rules on names, numbers and accounts give its category."),
            ("Report", "pandas does the sums; charts are SVG drawn in Python, so the report is one file that works offline."),
        ],
        "sample": (
            "$ mpesa-analyser summary statement.pdf\n"
            "Read 470 transactions from 14 pages. 464 of 464 balances add up.\n"
            "\n"
            "  Income        KES    509,900   (84,816 a month)\n"
            "  Spending      KES    467,641   (77,787 a month)\n"
            "  Charges       KES      1,311   (36 charges)\n"
            "  Fuliza        KES     24,568   (28 times)"
        ),
        "image": "mpesa-analyser",
        "image_alt": "The top of an mpesa-analyser report: KES 77,787 spent a month on average of KES 84,816 coming in, five totals, and a monthly chart of income against spending.",
        "practised": [
            ("c-datasci", "cleaning a messy source, exploring it with pandas, and charting it so the numbers are easy to read"),
            ("k-testing", "synthetic data from a known story, so every total has an exact expected value"),
            ("g-security", "privacy by design: nothing uploaded, passwords never on the command line, statements kept out of git"),
        ],
        "limits": [
            "Tested on generated statements in two layouts, not on every statement Safaricom has issued.",
            "Small shops with unusual names stay in \"Other bills and shops\" until you add a rule.",
            "Fuliza's daily charges aren't separate lines on the statement, so they aren't counted.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/mpesa-analyser"), ("See the demo report", SITE + "/mpesa-analyser/")],
    },
    {
        "slug": "kenya-fuel-tracker",
        "repo": "kenya-fuel-tracker",
        "name": "kenya-fuel-tracker",
        "title": "What fuel costs in Kenya, collected and checked every month",
        "vlan": 40,
        "year": 2026,
        "team": "Solo",
        "kind": "Data pipeline",
        "oneliner": "Collects EPRA's pump prices for every town and Kenya's consumer price index on a schedule, checks them, keeps the history and publishes a dashboard.",
        "summary": (
            "A scheduled pipeline in GitHub Actions that reads EPRA's maximum pump prices for more than 220 towns and the "
            "KNBS consumer price index through the IMF's data API, checks them, merges them into CSV files in the "
            "repository and rebuilds a static dashboard: Nairobi's prices now and since November 2024, fuel against prices "
            "in general, every town's price, inflation since 2014 and the biggest monthly moves."
        ),
        "why": (
            "Fuel prices are reset on the 14th of every month and drive what everything else costs, but EPRA's page only "
            "keeps about two years and nobody lines them up against inflation. This keeps the full record and answers the "
            "questions people actually ask: what does fuel cost in my town, and is it rising faster than everything else?"
        ),
        "proof": "22 tests on saved copies of each source, CI on Python 3.11 to 3.13, and checks on the real data before every save",
        "tests": 22,
        "ci": True,
        "stack": ["Python", "GitHub Actions", "SDMX"],
        "features": [
            "Runs daily but only visits a source when new data is due, so most days it makes no requests at all.",
            "Reads robots.txt, names itself honestly, backs off when refused and never tries to get past a bot check.",
            "Refuses data that fails its checks, and stops rather than misreading a page whose columns change.",
            "Works out what filling up costs in any town, and publishes the latest prices as a JSON feed.",
            "Handles real-world mess: a price list reissued the next day and a review that came four days late.",
        ],
        "how": [
            ("Fetch", "The standard library's HTMLParser reads EPRA's 6,000-row table; xml.etree reads the IMF's SDMX."),
            ("Check", "Prices, towns, period lengths, Nairobi jumps and month gaps are checked before anything is written."),
            ("Publish", "New rows are merged and logged, SVG charts are drawn in Python, and Actions commits only on a change."),
        ],
        "sample": (
            "$ python -m fueltracker update --force\n"
            "EPRA: 6038 rows read, 6038 new, 0 corrected\n"
            "IMF: 153 months, 0 new, 0 revised\n"
            "Added 6,038 pump prices for 27 periods, 15 Nov 2024 to 14 Jan 2027.\n"
            "\n"
            "$ python -m fueltracker check\n"
            "0 problems"
        ),
        "image": "kenya-fuel-tracker",
        "caption": ("Open the live dashboard", ", rebuilt from real EPRA and KNBS figures whenever they change."),
        "image_alt": "The top of the dashboard: Nairobi's petrol at KES 223.96, diesel 224.76 and kerosene 195.24 a litre, each down on last month and up on a year ago, above a step chart of prices since November 2024.",
        "practised": [
            ("c-datasci", "collecting, cleaning and charting public data, and indexing two series to compare them fairly"),
            ("k-netprog", "HTTP from code: timeouts, status codes, retries with back-off and robots.txt"),
            ("k-testing", "tests on saved copies of each source, including pages that changed shape"),
        ],
        "limits": [
            "Pump prices start in November 2024, the oldest period on EPRA's page when collection began.",
            "Consumer price figures reach the IMF a few months after KNBS publishes them.",
            "Prices are the maximum a station may charge; many charge a little less.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/kenya-fuel-tracker"), ("See the dashboard", SITE + "/kenya-fuel-tracker/")],
    },
    {
        "slug": "daraja-starter",
        "repo": "daraja-starter",
        "name": "daraja-starter",
        "title": "Taking M-Pesa payments without trusting what you can't check",
        "vlan": 50,
        "year": 2026,
        "team": "Solo",
        "kind": "Payments API",
        "oneliner": "Takes M-Pesa payments through Safaricom's Daraja API: STK Push, callbacks checked before they count, and lost callbacks reconciled.",
        "summary": (
            "A small server and checkout page for M-Pesa Express (STK Push). It sends the PIN prompt, settles each "
            "payment from Safaricom's callback exactly once, confirms \"paid\" with Daraja's own status query in "
            "production, and settles payments whose callback never came. TypeScript on Node 22 with no dependencies, "
            "SQLite for storage, and a fake Daraja so the whole flow runs without a Safaricom account."
        ),
        "why": (
            "Most STK Push examples stop at sending the request and printing the callback. In a real shop the callback "
            "isn't signed, so anyone who learns the URL can post \"paid\"; it can get lost while the server is down; "
            "customers tap Pay twice; and prompts get abandoned. Each of those costs a small business money or a customer."
        ),
        "proof": "45 tests against a fake Daraja, including Safaricom's own password example, and CI on Node 22 and 24 that pays through the demo",
        "tests": 45,
        "ci": True,
        "stack": ["TypeScript", "Node.js", "SQLite"],
        "features": [
            "A secret callback URL, with a forged \"paid\" held for review when Daraja's status query disagrees.",
            "Each payment settles exactly once, so duplicate callbacks and callbacks racing a status query do no harm.",
            "Lost callbacks settled by status query, abandoned prompts timed out, and retries made safe with idempotency keys. A push that got no answer is held for review, never called unpaid.",
            "A limit of five requests a minute per address and one open prompt per phone, so the checkout can't be used to spam strangers.",
        ],
        "how": [
            ("Push", "The client caches the OAuth token, builds the password from shortcode, passkey and Nairobi time, and maps Daraja's error codes."),
            ("Settle", "The raw callback is saved, Safaricom is acknowledged at once, then one SQL update settles the payment only if it is still pending."),
            ("Reconcile", "Every 15 seconds, payments pending for 30 seconds are checked with the status query; a query never overturns a callback."),
        ],
        "sample": (
            "$ npm run demo\n"
            "Demo running. Open http://localhost:3000\n"
            "  The fake Daraja is at http://127.0.0.1:4001; nothing leaves your machine.\n"
            "\n"
            "  push sent: payment 17003e76-3426-448b-af6a-bca7002fde17, KES 1 to 254708***149, ws_CO_20261219162418000001\n"
            "  callback 1 from 127.0.0.1: paid, confirmed"
        ),
        "image": "daraja-starter",
        "image_alt": "The demo checkout, laid out like a till receipt for a KES 1 coffee order and waiting for the customer's PIN, beside a pretend phone asking whether to pay KES 1 to Kibanda Coffee.",
        "caption": ("Run the demo", ": a fake Daraja plays M-Pesa and a pretend phone answers the prompt, so it needs no Safaricom account."),
        "practised": [
            ("g-security", "unsigned webhooks, secrets in URLs, verifying with the source, and logs without phone numbers"),
            ("k-netprog", "an HTTP API on node:http with timeouts, retries, rate limits and status codes that mean something"),
            ("k-testing", "a fake of the external service that checks requests like the real one, so tests can play every ending"),
        ],
        "limits": [
            "Only STK Push and its status query; no C2B, B2C or reversals.",
            "Tested against a fake that follows Safaricom's documentation, not every quirk of the real sandbox.",
            "One server process: the rate limit lives in memory and SQLite suits one machine.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/daraja-starter"), ("Run the demo", "https://github.com/LEONARD-CCNA/daraja-starter#run-it")],
    },
    {
        "slug": "deadline-tracker",
        "repo": "deadline-tracker",
        "name": "Deadlines",
        "title": "Every CAT, assignment and exam, in the order they're due",
        "vlan": 50,
        "year": 2026,
        "team": "Solo",
        "kind": "Android app",
        "oneliner": "An Android app that shows students what's due first, warns of busy weeks before they arrive, and reminds them before each deadline.",
        "summary": (
            "An Android app in Kotlin and Jetpack Compose for keeping a semester's deadlines in one place. It groups them "
            "by urgency with plain-word countdowns, shows the next two weeks as a bar per day and calls out busy stretches, "
            "and reminds you a day and three hours before each one. Room stores everything on the phone and WorkManager "
            "runs the reminders, with no account and nothing sent anywhere."
        ),
        "why": (
            "A semester is a pile of deadlines from five or six units, each announced in a different class or group chat, "
            "and they bunch up: three CATs in one week is normal. The app answers three questions at a glance: what's next, "
            "what's late, and which week is going to be hard."
        ),
        "proof": "48 tests on the JVM with Robolectric, from the scheduling rules to the whole app driven through its screens, plus Android lint and an R8 release build on every push",
        "tests": 48,
        "ci": True,
        "stack": ["Kotlin", "Jetpack Compose", "Room", "WorkManager"],
        "features": [
            "Groups deadlines into overdue, today, tomorrow, the next 7 days and later, with countdowns like \"in 2 days 4 h\".",
            "Shows the next two weeks as a bar per day and warns when three deadlines fall within three days.",
            "Reminds a day and three hours before, with a Mark done button on the reminder; finishing, moving or deleting a deadline updates its reminders.",
            "Colours each unit next to its code, undoes deletes, and works in light and dark themes.",
        ],
        "how": [
            ("Rules", "Groups, countdowns, workload, busy stretches and reminder times are plain Kotlin functions of the deadlines, the time and the time zone."),
            ("Data", "Room stores units and deadlines, and one repository is the only writer, so saving a deadline always reschedules its reminders."),
            ("Screens", "Compose screens read ViewModel state; reminders run through WorkManager and check the deadline is still open before notifying."),
        ],
        "sample": (
            "$ ./gradlew testDebugUnitTest\n"
            "ScheduleTest > today means today in Nairobi, not in UTC PASSED\n"
            "ScheduleTest > three deadlines within three days make a busy stretch PASSED\n"
            "RemindersTest > aDeadlineGetsTwoRemindersWithTheRightDelays PASSED\n"
            "RemindersTest > finishedOrDeletedDeadlinesStayQuiet PASSED\n"
            "UiTest > deletingOffersUndo PASSED"
        ),
        "image": "deadline-tracker",
        "image_alt": "Two phone screens. The home screen counts down 11 hours 59 minutes to tonight's socket chat lab, shows a two-week bar chart with a busy stretch from Monday to Wednesday in red, and lists overdue, today and next-7-days deadlines. The edit screen shows CAT 2 for unit BSD 3204, due Mon 21 Dec 2026 at 09:00, worth 15%.",
        "caption": ("See all the screenshots", ", rendered from the app's own screens by its screenshot tests."),
        "practised": [
            ("k-ase", "the rules kept in plain functions, one repository as the only writer, and small explicit dependencies"),
            ("k-testing", "a fixed clock and time zone, in-memory databases, WorkManager's test tools, UI and screenshot tests"),
            ("k-java", "Kotlin on the JVM: coroutines, flows and the java.time API"),
        ],
        "limits": [
            "One phone only: no sync or backup beyond Android's own app backup.",
            "Reminder times are fixed at a day and three hours before.",
            "The APK is signed with a development key, so it's for trying out, not the Play Store.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/deadline-tracker"), ("See all the screenshots", "https://github.com/LEONARD-CCNA/deadline-tracker/tree/main/docs/screenshots")],
    },
    {
        "slug": "duka-pos",
        "repo": "duka-pos",
        "name": "Duka POS",
        "title": "A till for a small Kenyan shop: cash, M-Pesa and VAT",
        "vlan": 50,
        "year": 2026,
        "team": "Solo",
        "kind": "Web app",
        "oneliner": "A point-of-sale system for a small shop: scan items, take cash, M-Pesa or both, print a receipt and cash up at the end of the day.",
        "summary": (
            "Cashiers scan items and take cash, M-Pesa or a split of the two; stock goes down, VAT is taken out of the "
            "shelf price, and an 80mm receipt prints. Managers add products, receive deliveries and count stock, give "
            "refunds, read an audit log and cash up with an end-of-day report. C# and ASP.NET Core Razor Pages, with the "
            "shop's rules in their own library and everything in one SQLite file on the shop's own computer."
        ),
        "why": (
            "A duka runs on a notebook, a calculator and M-Pesa messages, so at closing time nobody can say what the drawer "
            "should hold or which items are running out. A till has to be quick for the cashier and hard to cheat: one "
            "M-Pesa SMS shown twice, a price changed mid-sale or a cashier giving refunds are exactly what goes wrong."
        ),
        "proof": "88 tests on Linux and Windows, from VAT arithmetic to the whole web app driven in memory, then the published app is started and signed in to",
        "tests": 88,
        "ci": True,
        "stack": ["C#", "ASP.NET Core", "Razor Pages", "SQLite"],
        "features": [
            "Cash, M-Pesa or both; change only ever in cash, and each M-Pesa code can pay for one sale only.",
            "VAT taken out of VAT-inclusive prices for standard, zero-rated and exempt goods, agreeing with the receipts to the cent.",
            "Stock checked at scanning and again at payment, deliveries and counts recorded, and low stock flagged.",
            "PIN sign-in with lockout, cashier and manager roles enforced in the business layer, and an audit log of every sensitive change.",
            "One-tap backup of the whole shop, checked before it's handed over, even in the middle of a sale.",
        ],
        "how": [
            ("Core", "A class library holds every rule: staff, catalogue, till, refunds and reports, each operation one SQLite transaction."),
            ("Web", "Razor Pages on top, posting forms and redirecting, so refreshing the till never scans or charges twice."),
            ("Tests", "xUnit with a real temporary database and a clock the tests set, plus the whole web app run in memory like a browser."),
        ],
        "sample": (
            "             DUKA LA AMANI\n"
            "----------------------------------------\n"
            "Maize flour 2kg  1 x 210.00     210.00 Z\n"
            "Cooking oil 1L   1 x 380.00     380.00 A\n"
            "TOTAL                        KES 845.00\n"
            "M-Pesa TLK3Q9XB2M                500.00\n"
            "Cash                             500.00\n"
            "Change                           155.00\n"
            "A 16% on 570.00               VAT 78.62"
        ),
        "image": "duka-pos",
        "image_alt": "The Duka POS till as a cashier sees it: maize flour, cooking oil, sugar, two loaves and three packets of milk in the basket, KES 1,105.00 to pay, and KES 700 cash plus KES 500 by M-Pesa entered with its code.",
        "caption": ("See all the screenshots", ", taken from the running demo shop by a browser in CI."),
        "practised": [
            ("k-aap", "a layered .NET application in C#: a class library for the rules, Razor Pages on top, SQLite underneath"),
            ("k-ase", "one place for every rule, roles checked below the pages, transactions and an audit log"),
            ("k-testing", "a controllable clock, real temporary databases and in-memory tests of the whole web app"),
            ("g-security", "PIN hashing and lockout, anti-forgery tokens, parameterised SQL and a strict content security policy"),
        ],
        "limits": [
            "Not a KRA eTIMS system: a VAT-registered business still has to issue eTIMS invoices.",
            "M-Pesa payments are checked by their code, not confirmed with Safaricom's API.",
            "Refunds are for whole sales only.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/duka-pos"), ("See all the screenshots", "https://github.com/LEONARD-CCNA/duka-pos/tree/main/docs/screenshots")],
    },
    {
        "slug": "lan-chat",
        "repo": "lan-chat",
        "name": "lan-chat",
        "title": "Chat for an office network, over TCP sockets",
        "vlan": 20,
        "year": 2026,
        "team": "Solo",
        "kind": "Network app",
        "oneliner": "Chat rooms and private messages for an office network: one server, a terminal client that finds it by itself, and no internet needed.",
        "summary": (
            "One person runs the server and everyone else runs the client, which finds the server with a UDP broadcast. "
            "People join rooms, talk, send private messages and catch up on each room's recent history. Plain Java with no "
            "third-party libraries: TCP sockets, a line-based text protocol and a pair of virtual threads per connection, "
            "with defences against floods, huge lines, slow readers and dropped connections."
        ),
        "why": (
            "Office chat usually means a WhatsApp group on personal phones, or a service that stops when the internet does. "
            "A small chat server on the local network keeps working offline, and building one is the best way to meet what "
            "real servers deal with: many clients at once, slow ones, abusive ones and ones that vanish."
        ),
        "proof": "61 tests through real sockets, on Java 21 and 25 on Linux and Java 21 on Windows, then two clients talk through a real server",
        "tests": 61,
        "ci": True,
        "stack": ["Java", "TCP and UDP sockets", "Virtual threads", "JUnit"],
        "features": [
            "Finds the server by UDP broadcast, the way a printer search does; no IP address to type.",
            "Rooms with the last 50 messages kept, private messages, nickname changes and a who-is-here list.",
            "Fixed memory per client: lines capped at 1,024 bytes and a bounded outbox, so a slow reader is cut off instead of slowing everyone.",
            "A token bucket per person against floods, idle timeouts, and control characters stripped so nobody can repaint another screen.",
        ],
        "how": [
            ("Protocol", "One UTF-8 line per command or event, such as JOIN, MSG and PM, so even nc works as a client."),
            ("Server", "All shared state sits in one Hub behind one lock; each connection has a reader and a writer virtual thread."),
            ("Discovery", "The client broadcasts a question on every network it's on, and each server answers with its name and port."),
        ],
        "sample": (
            "$ java -jar lan-chat.jar client --nick brian\n"
            "Looking for a chat server on this network...\n"
            "Found office-chat at 192.0.2.2:4040\n"
            "* You joined #general\n"
            "In #general: amani, brian\n"
            "[#general] brian: anyone for lunch?\n"
            "(private to amani) 1pm at the usual place?\n"
            "(private from amani) yes, see you there\n"
            "Rooms: #general (2), #sales (1)"
        ),
        "image": "lan-chat",
        "caption": ("Run it yourself", ": a real session with one server and two clients, as captured."),
        "image_alt": "Three terminals from one real session. The server, office-chat, listens on port 4040 and logs two people leaving. Amani's and Brian's clients each find the server by themselves, join #general, and show Brian's message to the room and the private messages between them.",
        "practised": [
            ("k-netprog", "TCP server and client sockets, UDP broadcast, a text protocol, timeouts and dropped connections"),
            ("k-dist", "shared state under one lock, per-connection threads, back-pressure and failure of slow or vanished clients"),
            ("k-java", "virtual threads, concurrent queues and the java.net API, with no outside libraries"),
            ("k-testing", "a real server on a free port in every test, a clock the tests move, and 20 clients at once"),
        ],
        "limits": [
            "No encryption or accounts: meant for a trusted office network.",
            "Terminal client only, with no desktop or phone app.",
            "History lives in memory, so a server restart clears it.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/lan-chat")],
    },
    {
        "slug": "food-price-forecasting",
        "repo": "ARTIFICIAL-INTELLIGENCE-ASSIGNMENT-3",
        "name": "Food price forecasting",
        "title": "Forecasting Kenyan food prices from fuel prices",
        "vlan": 40,
        "year": 2026,
        "team": "Team of five",
        "kind": "Machine learning",
        "oneliner": "Three models written from scratch in Common Lisp to forecast Nairobi maize, cooking oil and bread prices.",
        "summary": (
            "Can fuel prices, inflation and the shilling's exchange rate predict what maize, cooking oil and bread "
            "will cost next month? Our group took 78 months of real Nairobi market data from the World Food "
            "Programme and the World Bank, and built three models with no machine-learning libraries at all: "
            "ridge regression, a 200-tree random forest and an LSTM neural network, all written from scratch in Common Lisp."
        ),
        "why": (
            "When fuel prices rise in Kenya, food prices follow, but how closely and how fast? It's a question "
            "that matters to every household budget, and a good test of whether machine learning can beat the "
            "simplest forecast of all: same as last month."
        ),
        "proof": "Evaluated with walk-forward validation on real data",
        "tests": None,
        "ci": False,
        "stack": ["Common Lisp", "SBCL", "time-series feature engineering"],
        "features": [
            "Every component written from scratch: a CSV parser, time-series assembly, feature engineering, three models and the evaluation.",
            "Evaluated with walk-forward validation, the way a forecaster would really be used: retrain every month, predict the next.",
            "The random forest beat the same-as-last-month baseline for maize and bread. Linear regression won for cooking oil.",
            "The exchange rate and consumer prices carried more signal than diesel on its own, a finding we reported honestly rather than forcing the original hypothesis.",
        ],
        "how": [
            ("Data", "WFP market prices and World Bank exchange rate and inflation series, July 2014 to December 2020, with gaps filled by linear interpolation."),
            ("Features", "19 features a month: fuel prices and their lags, a fuel index, inflation, the exchange rate, earlier prices and the season."),
            ("Models", "Ridge regression solved with Gaussian elimination, a random forest of CART trees, and an LSTM with hand-derived backpropagation and the Adam optimiser."),
        ],
        "sample": (
            "Walk-forward results, Oct 2019 to Dec 2020 (RMSE in KES)\n"
            "\n"
            "Maize (1 kg)           naive 4.22   random forest 3.91\n"
            "Vegetable oil (1 L)    naive 12.75  linear regression 11.03\n"
            "Bread (400 g)          naive 0.89   LSTM 0.80"
        ),
        "image": None,
        "image_alt": "",
        "practised": [
            ("k-ai", "regression, decision trees, ensembles and recurrent neural networks, built from first principles"),
        ],
        "limits": [
            "Only 60 training months, so simple models are the most consistent and the gains over the baseline are modest.",
            "The test window includes the COVID-19 shock, a period the training years never saw.",
        ],
        "links": [("Read the code and results", "https://github.com/LEONARD-CCNA/ARTIFICIAL-INTELLIGENCE-ASSIGNMENT-3")],
    },
    {
        "slug": "hikers-home",
        "repo": "Hikers-tv-update-",
        "name": "Hikers Home",
        "title": "A launcher for my smart TV",
        "vlan": 50,
        "year": 2026,
        "team": "Solo",
        "kind": "Android TV app",
        "oneliner": "A fast, remote-friendly home screen for my Android TV, built in Kotlin with Compose for TV.",
        "summary": (
            "The stock home screen on my Hikers Android TV was slow and cluttered, so I replaced it. Hikers Home "
            "is a launcher built for a TV remote: a clock header, a pinned row of favourite apps, every installed "
            "app sorted by how recently it was used, and a settings screen for themes and tile sizes."
        ),
        "why": (
            "A TV is used from across the room with five buttons. Every screen had to work with arrow keys alone, "
            "and the app I open most had to be one press away."
        ),
        "proof": "Tests and an APK built by GitHub Actions on every push",
        "tests": None,
        "ci": True,
        "stack": ["Kotlin", "Jetpack Compose for TV", "GitHub Actions"],
        "features": [
            "Registers as the TV's default home screen, so it fully replaces the stock launcher.",
            "Long-press menus to open, pin, reorder, hide, inspect or uninstall any app, all reachable with arrow keys.",
            "Six background themes and adjustable tile sizes.",
            "Home always comes back to the home screen, Back never closes it, and new apps appear by themselves.",
            "GitHub Actions tests it and builds a fresh APK on every push, installed on the TV over the network with ADB.",
        ],
        "how": [
            ("Data", "A repository class lists installed apps, loads their icons and reads usage stats once Usage Access is granted."),
            ("Screens", "Compose for TV screens for home and settings, with focus animations designed for a remote."),
            ("Ship", "CI builds the APK; `adb connect` and `adb install` put it on the TV."),
        ],
        "sample": (
            "$ adb connect 192.168.1.40:5555\n"
            "$ adb install -r app-debug.apk\n"
            "Success"
        ),
        "image": None,
        "image_alt": "",
        "practised": [],
        "limits": [],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/Hikers-tv-update-")],
    },
    {
        "slug": "support-chatbot",
        "repo": "JAVASCRIPT",
        "name": "Support chatbot",
        "title": "A customer support chatbot",
        "vlan": 50,
        "year": 2024,
        "team": "Solo",
        "kind": "Web app",
        "oneliner": "A web chat that answers booking, pricing and refund questions for a small service business.",
        "summary": (
            "A support assistant for a small service business. It answers questions about bookings, pricing, "
            "refunds and consultations through a simple web chat, and it holds a short conversation to take a booking: it asks for a date, understands the answer and refuses one that can't be right."
        ),
        "why": (
            "Most questions a small business gets are the same ten questions. Answering them instantly frees "
            "people for the ones that need a person."
        ),
        "proof": "15 tests, from reading dates to the server's limits, run in CI on Node 20, 22 and 24",
        "tests": None,
        "ci": True,
        "stack": ["Node.js", "Express", "JavaScript", "node:test"],
        "features": [
            "Whole-word matching, so \"hi\" doesn't fire inside words like \"this\" or \"shipping\".",
            "Reads dates the way people write them: 24 December, 24/12/2026, tomorrow or next Friday.",
            "Replies are rendered as plain text, so nothing a user types can run as code on the page, backed by a content security policy and a rate limit.",
            "The server keeps nothing between messages, so it can restart without anyone losing their place.",
        ],
        "how": [
            ("Rules", "Each topic is a list of words and an answer, checked in order, so the more specific question wins."),
            ("Conversation", "The answer says what the bot is waiting for, and the page sends that back with the next message."),
            ("Dates", "Dates are plain calendar days, and today is worked out in Nairobi time wherever the server runs."),
        ],
        "sample": (
            "You:      I want to book an appointment\n"
            "Support:  What date would you like for your booking?\n"
            "You:      31/02/2027\n"
            "Support:  That date isn't in the calendar. What other date would suit you?\n"
            "You:      24 January\n"
            "Support:  Thank you. I've noted your booking for Sunday 24 January 2027."
        ),
        "image": None,
        "image_alt": "",
        "practised": [],
        "limits": [
            "A demo of the conversation: bookings aren't saved, and the contact details are placeholders.",
            "It follows rules rather than a language model, so it only knows the topics it was given.",
        ],
        "links": [("Read the code", "https://github.com/LEONARD-CCNA/JAVASCRIPT")],
    },
]

# Earlier work: listed on the home page and the map, linking straight to GitHub.
EARLIER = [
    {"slug": "acilah", "name": "ACILAH", "vlan": 50, "year": 2024, "stack": "Python, Django",
     "oneliner": "Django web app for an SDG research and innovation programme: research documents, innovation projects and team messages.",
     "url": "https://github.com/LEONARD-CCNA/ACILAH"},
    {"slug": "first-portfolio", "name": "My first portfolio site", "vlan": 50, "year": 2025, "stack": "HTML, CSS, JavaScript",
     "oneliner": "Data-analysis labs, dashboards and Cisco certificates, on GitHub Pages.",
     "url": "https://leonard-ccna.github.io/MY-WEBSITE/"},
    {"slug": "mysql-labs", "name": "MySQL labs", "vlan": 40, "year": 2025, "stack": "SQL, MySQL",
     "oneliner": "SQL labs: joins, ordering and limiting, and a successful-movies case study.",
     "url": "https://github.com/LEONARD-CCNA/MYSQL-"},
    {"slug": "data-science-labs", "name": "Data science labs", "vlan": 40, "year": 2025, "stack": "Spreadsheets",
     "oneliner": "Labs from Cisco's Introduction to Data Science: pivot tables, pivot charts and an ice cream shop sales case study.",
     "url": "https://github.com/LEONARD-CCNA/Data-Science-projects", "courses": ["c-datasci"]},
    {"slug": "git-assignment", "name": "Git and GitHub assignment", "vlan": 50, "year": 2025, "stack": "Git",
     "oneliner": "KCA University assignment: committing and pushing files from Git Bash.",
     "url": "https://github.com/LEONARD-CCNA/assignment-one"},
]

SKILLS = [
    ("IT support and networking", [
        "Hardware and software troubleshooting", "Windows and Linux administration",
        "Routing, switching, VLANs and wireless", "OSPF, access control lists and NAT",
        "Firewalls, network defense and security monitoring", "Backups, accounts and endpoint security",
    ]),
    ("Data analysis", [
        "Python and pandas", "SQL with MySQL and SQLite", "Spreadsheets and pivot tables",
        "Cleaning, visualising and reporting on data", "Time-series forecasting",
    ]),
    ("Software development", [
        "Python, Java, Kotlin, C# and TypeScript", "PowerShell and Bash scripting", "Android with Jetpack Compose and Room",
        "ASP.NET Core, Java Servlets, Node.js and Django", "TCP and UDP sockets", "React Native, Expo, Next.js and Supabase",
        "Automated tests with pytest, JUnit and xUnit", "Git, GitHub Actions and Docker",
    ]),
]

EDUCATION = [
    ("2024 to now", "BSc Software Development", "KCA University, Nairobi. Continuing student."),
    ("2024 to 2025", "Cisco Networking Academy",
     "The full CCNA course series, plus Network Defense, Data Analytics Essentials and Introduction to Data Science."),
    ("2025", "Google certificates on Coursera",
     "The IT Support Professional Certificate (five courses) and five courses from the Data Analytics certificate."),
]

CERTS = [
    ("IT Support Professional Certificate", "Google", "Mar 2025", "Coursera", "https://www.coursera.org/account/accomplishments/specialization/DDW7SWI1TB9B"),
    ("Analyze Data to Answer Questions", "Google", "Mar 2025", "Coursera", "https://www.coursera.org/account/accomplishments/verify/6FQDKAU11J5G"),
    ("Process Data from Dirty to Clean", "Google", "Mar 2025", "Coursera", "https://www.coursera.org/account/accomplishments/verify/99TM055YBIGQ"),
    ("Prepare Data for Exploration", "Google", "Mar 2025", "Coursera", "https://www.coursera.org/account/accomplishments/verify/TUYE5K74UL9J"),
    ("Ask Questions to Make Data-Driven Decisions", "Google", "Mar 2025", "Coursera", "https://www.coursera.org/account/accomplishments/verify/V3SP2K81UGX6"),
    ("Foundations: Data, Data, Everywhere", "Google", "Feb 2025", "Coursera", "https://www.coursera.org/account/accomplishments/verify/MBXH78YZAJ71"),
    ("CCNA: Enterprise Networking, Security, and Automation", "Cisco", "Feb 2025", "Credly", "https://www.credly.com/badges/14f32e15-cd85-41e5-8b9c-d3753cf3e707"),
    ("Introduction to Data Science", "Cisco", "Feb 2025", "Credly", "https://www.credly.com/badges/ee9882e2-c18b-4180-bc11-309994b76c75"),
    ("Data Analytics Essentials", "Cisco", "Feb 2025", "Credly", "https://www.credly.com/badges/c81e78db-2f69-4492-a177-ab14d61b9236"),
    ("Network Defense", "Cisco", "Jan 2025", "Credly", "https://www.credly.com/badges/9a63eed9-8b60-4d30-bda2-5130467ac5d8"),
    ("CCNA: Switching, Routing, and Wireless Essentials", "Cisco", "Jan 2025", "Credly", "https://www.credly.com/badges/e0c5c94e-8cfc-4fc0-a15b-712a47a3a04b"),
    ("CCNA: Introduction to Networks", "Cisco", "Jan 2025", "Credly", "https://www.credly.com/badges/7308834e-cc89-4fea-a56f-030728fc9e5f"),
    ("English for IT 1", "Cisco", "Jan 2025", "Credly", "https://www.credly.com/badges/1747d33c-a420-4e56-9f3a-c56e5c5a4197"),
]
