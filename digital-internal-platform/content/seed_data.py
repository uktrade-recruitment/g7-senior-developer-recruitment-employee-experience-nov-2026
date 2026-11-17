"""Fictional example content for the seed_pages management command.

Everything here is invented. Links between pages are written as
``[[page-slug|Link text]]`` and resolved to real internal links by the command.

Body parts are ``(kind, value)`` tuples:

- ``("h2", "Heading")`` and ``("h3", "Heading")``
- ``("text", "<p>Rich text</p>")``
- ``("table", [["Header", "Header"], ["Cell", "Cell"]])``
"""

from typing import Any

CONTACT_HR = "people-team@example.org"
CONTACT_FACILITIES = "facilities@example.org"
CONTACT_IT = "it-support@example.org"
CONTACT_WELLBEING = "wellbeing@example.org"
CONTACT_SECURITY = "security@example.org"

SECTIONS: list[dict[str, Any]] = [
    {
        "title": "Working here",
        "slug": "working-here",
        "intro": "Guidance on how, when and where we work.",
        "pages": [
            {
                "title": "Flexible working",
                "slug": "flexible-working",
                "description": "How to ask for a change to your hours, working pattern or where you work.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>Everyone can ask for flexible working from their first day. "
                        "This page explains the options and how to make a request.</p>"
                        "<p>If you only want to change where you work, see "
                        "[[hybrid-working|Hybrid working]].</p>",
                    ),
                    ("h2", "Types of flexible working"),
                    (
                        "text",
                        "<ul><li>part-time hours</li><li>compressed hours</li>"
                        "<li>job sharing</li><li>staggered start and finish times</li></ul>",
                    ),
                    ("h2", "How to make a request"),
                    (
                        "text",
                        "<ol><li>Talk to your line manager about what you would like to change.</li>"
                        "<li>Agree a start date and a review date.</li>"
                        "<li>Your line manager records the agreement in the HR system.</li></ol>"
                        "<p>Your line manager will reply within 2 months.</p>",
                    ),
                    ("h2", "If your request is declined"),
                    (
                        "text",
                        "<p>Your line manager must give a business reason. You can ask for a "
                        "second opinion from your line manager's manager, or contact the "
                        "people team.</p>",
                    ),
                ],
            },
            {
                "title": "Hybrid working",
                "slug": "hybrid-working",
                "description": "What we expect from staff who split their time between the office and home.",
                "contact_email": CONTACT_HR,
                "updates": [
                    {
                        "update_time": "2026-03-10T09:30:00+00:00",
                        "name": "People team",
                        "note": "Clarified expectations for team days.",
                    }
                ],
                "body": [
                    (
                        "text",
                        "<p>We work in a hybrid way. Most roles spend part of the week in an "
                        "office and part working from home.</p>",
                    ),
                    ("h2", "Our approach"),
                    (
                        "text",
                        "<p>Agree a pattern with your team that balances collaboration with "
                        "focus time. Review it regularly as work changes.</p>"
                        "<p>If you need a different pattern, see "
                        "[[flexible-working|Flexible working]].</p>",
                    ),
                    ("h2", "Working from home"),
                    (
                        "text",
                        "<p>Make sure you have a safe place to work. You can order equipment "
                        "using the [[requesting-equipment-for-working-at-home|equipment request]] "
                        "guidance.</p>",
                    ),
                    ("h2", "Expected office days"),
                    (
                        "table",
                        [
                            ["Role type", "Office days per week"],
                            ["Office-based", "3"],
                            ["Hybrid", "2"],
                            ["Remote", "By agreement"],
                        ],
                    ),
                ],
            },
            {
                "title": "Working remotely overseas",
                "slug": "working-remotely-overseas",
                "description": "The rules and approvals you need before working from another country.",
                "contact_email": CONTACT_SECURITY,
                "body": [
                    (
                        "text",
                        "<p>You must get approval before working outside the country where "
                        "you are employed, even for a short time.</p>",
                    ),
                    ("h2", "Before you ask"),
                    (
                        "text",
                        "<p>Check that:</p><ul><li>your role can be done remotely</li>"
                        "<li>you have your line manager's agreement</li>"
                        "<li>you have read the security guidance on "
                        "[[cyber-security|cyber security]]</li></ul>",
                    ),
                    ("h2", "How to request approval"),
                    (
                        "text",
                        "<p>Send your line manager the country, dates and reason. They will "
                        "pass the request to the security team for a risk check.</p>",
                    ),
                    ("h3", "Tax and immigration"),
                    (
                        "text",
                        "<p>Working abroad can affect your tax and immigration status. You "
                        "are responsible for checking this before you travel.</p>",
                    ),
                ],
            },
            {
                "title": "Attendance management",
                "slug": "attendance-management",
                "description": "How to report an absence and what happens when you return to work.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>If you are unwell and cannot work, tell your line manager as early "
                        "as you can on the first day.</p>",
                    ),
                    ("h2", "Reporting an absence"),
                    (
                        "text",
                        "<ul><li>contact your line manager by phone or message</li>"
                        "<li>say how long you expect to be off</li>"
                        "<li>keep in touch if your absence lasts more than 3 days</li></ul>",
                    ),
                    ("h2", "Returning to work"),
                    (
                        "text",
                        "<p>Your line manager will hold a short return-to-work conversation. "
                        "For long-term conditions, they may suggest an "
                        "[[occupational-health|occupational health]] referral.</p>",
                    ),
                    ("h2", "Other types of leave"),
                    (
                        "text",
                        "<p>For bereavement, caring or emergency time off, see "
                        "[[special-leave|Special leave]].</p>",
                    ),
                ],
            },
            {
                "title": "Special leave",
                "slug": "special-leave",
                "description": "Paid time off for bereavement, caring responsibilities and emergencies.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>Special leave is paid time off in addition to your annual leave. "
                        "Your line manager approves it.</p>",
                    ),
                    ("h2", "Types of special leave"),
                    (
                        "table",
                        [
                            ["Reason", "Typical amount"],
                            ["Bereavement", "Up to 5 days"],
                            ["Emergency caring", "Up to 3 days"],
                            ["Jury service", "As required"],
                            ["Volunteering", "Up to 2 days a year"],
                        ],
                    ),
                    ("h2", "How to request special leave"),
                    (
                        "text",
                        "<p>Tell your line manager as soon as you can. In an emergency, you "
                        "can ask afterwards. See also "
                        "[[attendance-management|Attendance management]].</p>",
                    ),
                ],
            },
            {
                "title": "Travel and expenses",
                "slug": "travel-and-expenses",
                "description": "How to book work travel and claim back the costs.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>Travel should be necessary, good value for money and approved in "
                        "advance by your line manager.</p>",
                    ),
                    ("h2", "Booking travel"),
                    (
                        "text",
                        "<p>Book rail and air travel through the approved travel provider. "
                        "Choose standard class unless you have an agreed adjustment.</p>",
                    ),
                    ("h2", "Claiming expenses"),
                    (
                        "text",
                        "<ol><li>Keep your receipts.</li><li>Submit your claim within 3 months.</li>"
                        "<li>Your line manager approves it.</li></ol>",
                    ),
                    ("h2", "Daily limits"),
                    (
                        "table",
                        [
                            ["Item", "Limit"],
                            ["Breakfast", "£10"],
                            ["Lunch", "£15"],
                            ["Evening meal", "£25"],
                        ],
                    ),
                ],
            },
            {
                "title": "Offices",
                "slug": "offices",
                "description": "Where our offices are, when they are open and what facilities they have.",
                "contact_email": CONTACT_FACILITIES,
                "body": [
                    (
                        "text",
                        "<p>You can use any of our offices. Book a desk before you travel.</p>",
                    ),
                    ("h2", "Locations"),
                    (
                        "table",
                        [
                            ["Office", "Opening hours", "Facilities"],
                            [
                                "Riverside House",
                                "7am to 7pm",
                                "Cafe, showers, bike store",
                            ],
                            ["Market Square", "8am to 6pm", "Quiet rooms, prayer room"],
                            ["Northgate", "8am to 6pm", "Meeting suites"],
                        ],
                    ),
                    ("h2", "Visitors"),
                    (
                        "text",
                        "<p>Register visitors at least a day before they arrive. Visitors "
                        "must be escorted at all times.</p>",
                    ),
                ],
            },
        ],
    },
    {
        "title": "People and performance",
        "slug": "people-and-performance",
        "intro": "Guidance on objectives, feedback, recruitment and conduct.",
        "pages": [
            {
                "title": "Performance development",
                "slug": "performance-development",
                "description": "How we set objectives, give feedback and review performance.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>Good performance conversations happen all year, not just at the "
                        "end of it.</p>",
                    ),
                    ("h2", "Setting objectives"),
                    (
                        "text",
                        "<p>Agree 3 to 5 objectives with your line manager in the first "
                        "month of the performance year.</p>",
                    ),
                    ("h2", "Regular conversations"),
                    (
                        "text",
                        "<p>Meet your line manager at least once every 3 months to talk "
                        "about progress, wellbeing and development.</p>",
                    ),
                    ("h2", "Year-end review"),
                    (
                        "text",
                        "<p>You and your line manager each write a short summary. If "
                        "performance is a concern, see "
                        "[[managing-poor-performance|Managing poor performance]].</p>",
                    ),
                ],
            },
            {
                "title": "Managing poor performance",
                "slug": "managing-poor-performance",
                "description": "Guidance for managers and staff when performance falls below the standard.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>The aim is to help people improve. Most concerns are resolved "
                        "with an early, honest conversation.</p>",
                    ),
                    ("h2", "Informal stage"),
                    (
                        "text",
                        "<p>Explain the concern, listen to the reasons, and agree what "
                        "support is needed. Make a note of what was agreed.</p>",
                    ),
                    ("h2", "Formal stage"),
                    (
                        "text",
                        "<p>If there is not enough improvement, the manager sets clear "
                        "targets and a review date. The people team will support you "
                        "through this.</p>",
                    ),
                    ("h2", "Support for staff"),
                    (
                        "text",
                        "<p>You can bring a colleague or trade union representative to any "
                        "formal meeting. Health issues may need an "
                        "[[occupational-health|occupational health]] referral.</p>",
                    ),
                ],
            },
            {
                "title": "Recruitment",
                "slug": "recruitment",
                "description": "The hiring process and what managers need to do at each step.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>We recruit fairly and on merit. This page is for managers who "
                        "want to fill a vacancy.</p>",
                    ),
                    ("h2", "Before you advertise"),
                    (
                        "text",
                        "<ul><li>get approval for the post</li><li>agree the job description</li>"
                        "<li>choose an interview panel of at least 2 people</li></ul>",
                    ),
                    ("h2", "Stages of recruitment"),
                    (
                        "table",
                        [
                            ["Stage", "Typical time"],
                            ["Advert open", "2 weeks"],
                            ["Sifting", "1 week"],
                            ["Interviews", "1 to 2 weeks"],
                            ["Pre-employment checks", "4 weeks"],
                        ],
                    ),
                    ("h2", "Conflicts of interest"),
                    (
                        "text",
                        "<p>Panel members must declare any link to a candidate. See "
                        "[[declaring-outside-interests|Declaring outside interests]].</p>",
                    ),
                ],
            },
            {
                "title": "Declaring outside interests",
                "slug": "declaring-outside-interests",
                "description": "When and how to tell us about interests that could conflict with your work.",
                "contact_email": CONTACT_HR,
                "body": [
                    (
                        "text",
                        "<p>An outside interest is anything you do outside work that could "
                        "affect, or be seen to affect, your impartiality.</p>",
                    ),
                    ("h2", "What to declare"),
                    (
                        "text",
                        "<ul><li>paid second jobs</li><li>directorships and trusteeships</li>"
                        "<li>significant shareholdings</li><li>close relationships with suppliers or candidates</li></ul>",
                    ),
                    ("h2", "How to declare"),
                    (
                        "text",
                        "<p>Fill in the declaration form and send it to your line manager. "
                        "They decide whether any action is needed and keep a record.</p>",
                    ),
                    ("h2", "Keeping your declaration up to date"),
                    (
                        "text",
                        "<p>Review your declaration every year, and whenever your "
                        "circumstances change.</p>",
                    ),
                ],
            },
        ],
    },
    {
        "title": "Health and wellbeing",
        "slug": "health-and-wellbeing",
        "intro": "Support for your physical and mental health at work.",
        "pages": [
            {
                "title": "Occupational health",
                "slug": "occupational-health",
                "description": "How to get an independent medical assessment and workplace advice.",
                "contact_email": CONTACT_WELLBEING,
                "body": [
                    (
                        "text",
                        "<p>Occupational health gives independent advice about how your "
                        "health affects your work, and what adjustments could help.</p>",
                    ),
                    ("h2", "Who can be referred"),
                    (
                        "text",
                        "<p>Your line manager can refer you, or you can ask for a "
                        "referral. Referrals are confidential.</p>",
                    ),
                    ("h2", "What to expect"),
                    (
                        "text",
                        "<ol><li>A phone or video appointment, usually within 2 weeks.</li>"
                        "<li>A written report sent to you first.</li>"
                        "<li>A meeting with your line manager to agree any adjustments.</li></ol>",
                    ),
                    ("h2", "Related support"),
                    (
                        "text",
                        "<p>If you need equipment to work comfortably, see "
                        "[[requesting-equipment-for-working-at-home|Requesting equipment "
                        "for working at home]].</p>",
                    ),
                ],
            },
            {
                "title": "Requesting equipment for working at home",
                "slug": "requesting-equipment-for-working-at-home",
                "description": "How to order a chair, desk, monitor or other equipment for your home workspace.",
                "contact_email": CONTACT_WELLBEING,
                "updates": [
                    {
                        "update_time": "2026-06-02T10:56:00+01:00",
                        "name": "Wellbeing team",
                        "note": "Updated spending limits.",
                    }
                ],
                "body": [
                    (
                        "text",
                        "<p>This page is for staff who want to request:</p>"
                        "<ul><li>a chair</li><li>a desk</li><li>a monitor</li>"
                        "<li>essential accessories, such as a keyboard or mouse</li></ul>"
                        "<p>Anything not listed should not be bought using this scheme.</p>",
                    ),
                    ("h2", "Who is eligible"),
                    (
                        "text",
                        "<p>All employees are eligible, including staff on probation and "
                        "fixed-term contracts of at least 4 months.</p>"
                        "<p>You must first complete the display screen equipment training "
                        "and a home workspace self-assessment.</p>",
                    ),
                    ("h2", "Who is not eligible"),
                    (
                        "text",
                        "<p>Contractors and staff on contracts shorter than 4 months cannot "
                        "use this scheme. Speak to your line manager about borrowing "
                        "equipment from the office.</p>",
                    ),
                    ("h2", "How to purchase"),
                    (
                        "text",
                        "<ol><li>Decide which items you need.</li>"
                        "<li>Get your line manager's approval and keep a record of it.</li>"
                        "<li>Buy the items from a supplier of your choice.</li>"
                        "<li>Claim the cost back. See [[travel-and-expenses|Travel and expenses]] "
                        "for how claims work.</li></ol>",
                    ),
                    ("h2", "Budget limits"),
                    (
                        "table",
                        [
                            ["Item", "Maximum spend"],
                            ["Chair", "£250"],
                            ["Desk", "£200"],
                            ["Monitor", "£150"],
                            ["Keyboard and mouse", "£50"],
                        ],
                    ),
                    ("h2", "Ownership"),
                    (
                        "text",
                        "<p>You own the equipment you buy. You are responsible for "
                        "maintaining it and for disposing of it safely.</p>",
                    ),
                ],
            },
        ],
    },
    {
        "title": "IT and security",
        "slug": "it-and-security",
        "intro": "Help with technology and staying secure online.",
        "pages": [
            {
                "title": "Cyber security",
                "slug": "cyber-security",
                "description": "How to keep information safe and what to do if something goes wrong.",
                "contact_email": CONTACT_SECURITY,
                "body": [
                    (
                        "text",
                        "<p>Everyone is responsible for protecting the information we hold. "
                        "A few simple habits prevent most incidents.</p>",
                    ),
                    ("h2", "Everyday habits"),
                    (
                        "text",
                        "<ul><li>use a long, unique password for each service</li>"
                        "<li>turn on multi-factor authentication</li>"
                        "<li>lock your screen when you leave your desk</li>"
                        "<li>never share your login details</li></ul>",
                    ),
                    ("h2", "Spotting phishing"),
                    (
                        "text",
                        "<p>Be cautious of messages that create urgency, ask for "
                        "passwords, or contain unexpected links or attachments.</p>",
                    ),
                    ("h2", "Reporting an incident"),
                    (
                        "text",
                        "<p>Report anything suspicious straight away, even if you are not "
                        "sure. Use [[ask-it|Ask IT]] or email the security team. You "
                        "will not be blamed for reporting in good faith.</p>",
                    ),
                ],
            },
            {
                "title": "Ask IT",
                "slug": "ask-it",
                "description": "How to get help with laptops, accounts, software and access.",
                "contact_email": CONTACT_IT,
                "body": [
                    (
                        "text",
                        "<p>Ask IT is the first place to go for help with technology.</p>",
                    ),
                    ("h2", "What we can help with"),
                    (
                        "text",
                        "<ul><li>laptops and phones</li><li>accounts and passwords</li>"
                        "<li>software requests</li><li>access to shared drives</li></ul>",
                    ),
                    ("h2", "How to get help"),
                    (
                        "table",
                        [
                            ["Method", "When to use it"],
                            ["Online form", "Non-urgent requests"],
                            ["Phone", "You cannot work"],
                            ["Walk-in desk", "Hardware problems"],
                        ],
                    ),
                    ("h2", "Security concerns"),
                    (
                        "text",
                        "<p>For anything security related, read the "
                        "[[cyber-security|cyber security]] guidance first.</p>",
                    ),
                ],
            },
        ],
    },
]
