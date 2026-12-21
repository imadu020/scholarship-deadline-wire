#!/usr/bin/env python3
"""Scholarship Deadline Wire — static blog generator. Run: python3 build.py
Colour: hard deep emerald #00693C on pure white.
Editorial voice: 'the Wire desk' — no fake author personas or credentials.
Every post carries a checked-on date and an official-source box. Facts only from
official portals (HEC, CSC, programme sites); anything unverified is left out.
Host (planned): scholarship-deadline-wire.pages.dev"""
import json, os
from datetime import date as _date

BASE = "https://scholarship-deadline-wire.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 Dec 2026"
CHECKED_LONG = "5 December 2026"
INDEXNOW_KEY = "6515cdd5e23e92ff4ef1e79a3f29c312"
ACCENT = "#00693C"
SCHOLARPATH = "https://web.scholarpath.workers.dev"

NAV = [("/", "Home"), ("/deadline-calendar/", "Deadline Calendar"), ("/category/deadlines/", "Deadlines"),
       ("/category/playbooks/", "Playbooks"), ("/category/documents/", "Documents"),
       ("/saved/", "Saved"), ("/about/", "About")]

CATEGORIES = {
    "deadlines": "Deadlines",
    "playbooks": "Playbooks",
    "documents": "Documents",
}

# ---------------------------------------------------------------- posts
# blocks: ("h2", text) ("p", text) ("ul", [items]) ("sp", text) -> ScholarPath interlink paragraph
POSTS = [
 dict(
  slug="csc-via-hec-closing-5-january-2027-last-week-checklist",
  title="CSC via HEC closing 5 January 2027: the last-week checklist",
  category="deadlines",
  date="2026-12-04",
  deadline="2027-01-05",
  deadline_label="CSC via HEC (Type A) — closes 5 Jan 2027, 4:00 pm PKT",
  excerpt="The Chinese Government Scholarship route through HEC closes on 5 January 2027 at 4:00 pm Pakistan time. Two portals, one test score, 61 seats — here is the final-week order of work.",
  tags=["CSC", "China", "HEC", "Type A", "deadline"],
  source_name="HEC — Chinese Government Scholarship Program 2027-28",
  source_url="https://scholarship.hec.gov.pk",
  source_label="scholarship.hec.gov.pk",
  blocks=[
   ("p", "The Wire desk counts this as the biggest single deadline of the winter season for Pakistani students. The Chinese Government Scholarship Program for 2027-28, run by the China Scholarship Council (CSC) with the Higher Education Commission (HEC) as the nominating agency in Pakistan, closes on <strong>5 January 2027 at 4:00 pm Pakistan Standard Time</strong>. HEC has announced <strong>61 seats</strong> for Pakistani and AJK nationals: 25 for bachelor's, 21 for master's and 15 for PhD study. The award covers tuition, university accommodation, medical insurance and a monthly stipend under CSC rules. Airfare is not covered. This post is the last-week checklist — the order in which to finish, and the mistakes that quietly end applications every year."),
   ("h2", "The one rule that decides everything: two portals, both submitted"),
   ("p", "A CSC Type A application through HEC is not complete until it exists in <strong>two</strong> systems. First, the HEC scholarship portal, where you build your profile and apply under the Chinese Government Scholarship call. HEC has stated plainly that it considers only applications marked <strong>Submitted</strong> on its portal — a saved draft is not an application. Second, the CSC portal at campuschina.org, where you select <strong>Program Category Type A</strong> and enter HEC's agency number, <strong>5861</strong>. Submitting on one portal and not the other is the most common way strong candidates remove themselves from a competition they were qualified for. If you do only one thing after reading this page, check that both portals show a submitted status."),
   ("h2", "Your test score: HAT or USAT at 50 or above"),
   ("p", "HEC requires a valid test score for this call. Bachelor's applicants need the <strong>USAT</strong> (Undergraduate Studies Admission Test); master's and PhD applicants need the <strong>HAT</strong> (Higher Education Aptitude Test). The minimum is <strong>50 out of 100</strong> — below that, the application does not proceed, whatever your grades say. HEC accepts scores from its published validity windows, and test registration for this round through the Education Testing Council closed on 22 November 2026. So the last-week question is not 'can I still register?' but 'is the score I already hold valid and uploaded?' Open your HEC profile, confirm the score is recorded, and confirm the score report is among your uploaded documents. Bachelor's applicants should also note that HEC has made the China Scholastic Competency Assessment (CSCA) mandatory for undergraduate applicants — check the current sitting dates on the official CSCA channel before you assume your file is complete."),
   ("h2", "The last-week checklist, in order"),
   ("ul", [
     "<strong>Both portals submitted.</strong> HEC portal status reads Submitted; CSC portal application completed under Type A with agency number 5861.",
     "<strong>Test score in place.</strong> Valid HAT or USAT score of at least 50 out of 100 recorded on your HEC profile and the report uploaded.",
     "<strong>Documents match across portals.</strong> The degree, transcript, CNIC and passport details you entered on the HEC side are identical to the CSC side — names spelled the same way, dates in the same order.",
     "<strong>Study plan or research proposal uploaded.</strong> Written for the programme you actually named, not a generic template with another university's name left in it.",
     "<strong>University choices are real.</strong> The Chinese universities on your CSC form are ones that host CSC students in your field at your level.",
     "<strong>Confirmation saved.</strong> Download or screenshot the submission confirmation from both portals and keep them with your documents folder.",
   ]),
   ("h2", "What the final 72 hours should look like"),
   ("p", "Portals slow down near deadlines; that is not a warning, it is a pattern the Wire desk sees every cycle. Treat 2 January as your personal deadline for the CSC portal and 3 January for the final HEC check, leaving the last two days as repair time rather than writing time. If a document upload fails, you want the failure to happen while there is still a working day left to fix it. Do not start a new study plan in the final week — polish the one you have, check it against the programme description, and spend the saved hours on the mechanical checks above, because mechanical errors, not weak essays, are what close most files."),
   ("h2", "After you submit"),
   ("p", "HEC nominates from the submitted pool; nomination is not the award itself, and CSC and the Chinese universities complete the process on their side. Keep your phone number and email active and identical to the ones on your applications — a missed call or a bounced email at the nomination stage is a loss nobody announces. While you wait, use the time on the next deadline rather than refreshing the portal: Stipendium Hungaricum closes ten days later, on 15 January, and many of the same documents carry over."),
   ("sp", "ScholarPath's free tools can help you organise the paperwork side of this checklist — document checklists and application planning for Pakistani students are at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a>. The Wire reports the deadlines; ScholarPath helps you work through them."),
  ],
 ),
 dict(
  slug="commonwealth-shared-closing-8-december-2026-who-should-still-apply",
  title="Commonwealth Shared closing 8 December 2026: who should still apply",
  category="deadlines",
  date="2026-12-04",
  deadline="2026-12-08",
  deadline_label="Commonwealth Shared Scholarships — closes 8 Dec 2026, 16:00 GMT",
  excerpt="Closed 8 December 2026. Commonwealth Shared Scholarships shut at 16:00 GMT that day — what it means now, and the January deadlines to turn to.",
  tags=["Commonwealth", "UK", "masters", "deadline"],
  source_name="Commonwealth Scholarship Commission in the UK — Commonwealth Shared Scholarships",
  source_url="https://cscuk.fcdo.gov.uk/scholarships/commonwealth-shared-scholarships-applications/",
  source_label="cscuk.fcdo.gov.uk",
  blocks=[
   ("p", "This is the nearest deadline on the Wire's board, and it is not for everyone — which is exactly why it deserves a post of its own. Commonwealth Shared Scholarships for 2027/28 close at <strong>16:00 GMT on Tuesday 8 December 2026</strong>. In Pakistan that is <strong>9:00 pm the same evening</strong>. Applications are made through the Commonwealth Scholarship Commission's own system, CSC Central, and the Commission accepts nothing outside it — no emailed documents, no late uploads, no exceptions for a slow connection. The scholarships are for master's study in the UK beginning in September/October 2027, funded jointly by the CSC and participating UK universities."),
   ("h2", "What the award actually is"),
   ("p", "Commonwealth Shared is a <strong>taught master's</strong> scholarship — not undergraduate, not PhD. It covers approved tuition fees, return airfare, and a monthly living allowance (£1,712 a month at the 2026-27 rate, higher in London), with additional grants such as a thesis grant and study travel grant under the scheme's terms. The defining feature is the partnership: each award sits on a <strong>specific approved course at a specific participating university</strong>. You are not applying for a general pot of money to spend at any UK university — you are applying for one of the listed courses, and the university runs its own selection and nominates its chosen candidates to the CSC."),
   ("h2", "The eligibility test — run it honestly"),
   ("ul", [
     "<strong>Citizenship and residence:</strong> you are a citizen of an eligible Commonwealth country — Pakistan is on the list — or hold refugee status from one, and you are permanently resident in an eligible country.",
     "<strong>The degree:</strong> by September 2027 you hold a first degree of at least upper second class (2:1) standard, or a second-class degree plus a relevant postgraduate qualification. The CSC cannot substitute work experience for this requirement.",
     "<strong>Financial need:</strong> you must be unable to afford to study in the UK without this scholarship. This is a core condition of the scheme, not a formality.",
     "<strong>Availability:</strong> you can start your studies in the UK by the start of the academic year in September/October 2027.",
     "<strong>History:</strong> you have not studied or worked for one year or more in a high-income country.",
   ]),
   ("p", "If any line fails, the honest answer is that this award is not yours this year — and the four remaining days are better spent on the January deadlines (CSC via HEC on 5 January, Stipendium Hungaricum on 15 January), where your file is genuinely competitive. The Wire desk would rather lose you to the right deadline than watch you spend four days on the wrong one."),
   ("h2", "If you pass the test: the two-application rule"),
   ("p", "There are <strong>two</strong> applications, and both matter. You apply for the scholarship through CSC Central, and you apply <strong>separately to the university</strong> for a place on the course, through that university's own admissions system. Universities set their own course-application deadlines — some fall on the same 8 December date, some later — so read your chosen university's scholarship page today, not after you submit. Choose the course from the CSC's approved list for 2027/28; a course that is not on the list cannot carry the award, however strong your admission offer."),
   ("h2", "The final four days, hour by hour in spirit"),
   ("p", "Today: confirm the course is on the approved list and start both applications — the university one first if its deadline is also 8 December. Tomorrow: finish the CSC Central form, including the development-impact answers, which are the heart of this scheme — Shared Scholarships exist to fund study that benefits your home country, and selectors read those statements closely. Day three: referees and documents — chase anyone you are waiting on, politely and early in the day. Deadline day: submit by the afternoon Pakistan time. The system is busiest in the final hours, the Commission has said it cannot make allowances for difficulties at the deadline, and 9:00 pm arrives faster than anyone expects."),
   ("sp", "If you are weighing this against other UK routes, ScholarPath's scholarship listings for Pakistani students are at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> — check the eligibility logic there before you commit your four days."),
  ],
 ),
 dict(
  slug="stipendium-hungaricum-15-january-2027-hec-route-vs-direct-route",
  title="Stipendium Hungaricum 15 January 2027: HEC route vs direct route",
  category="deadlines",
  date="2026-12-04",
  deadline="2027-01-15",
  deadline_label="Stipendium Hungaricum — closes 15 Jan 2027, 2:00 pm CET",
  excerpt="Hungary's flagship scholarship closes 15 January 2027. For Pakistanis there is really one route — through HEC as Sending Partner — and one recurring misunderstanding to clear up.",
  tags=["Stipendium Hungaricum", "Hungary", "HEC", "deadline"],
  source_name="Stipendium Hungaricum — Tempus Public Foundation",
  source_url="https://stipendiumhungaricum.hu",
  source_label="stipendiumhungaricum.hu",
  blocks=[
   ("p", "Stipendium Hungaricum, the Hungarian Government's flagship scholarship programme, closes its 2027/28 application window on <strong>15 January 2027 at 2:00 pm Central European Time — 6:00 pm in Pakistan</strong>. The window opened on 15 November 2026. The programme is administered by the Tempus Public Foundation and covers tuition in full, a monthly stipend (HUF 43,700 at bachelor's, master's and one-tier master's level in the current call), a housing contribution and medical insurance, for study beginning in September 2027. Every year the Wire desk watches the same confusion cost Pakistani applicants their shot at it, so this post is built around one question: which route is actually yours?"),
   ("h2", "How the programme is wired: Sending Partners"),
   ("p", "Stipendium Hungaricum does not run as a single global free-for-all. It works through <strong>Sending Partners</strong> — the authority in each partner country that nominates candidates. Applications go into the central online system at apply.stipendiumhungaricum.hu, but they only move forward with your Sending Partner's nomination behind them. For Pakistan, the Sending Partner is the <strong>Higher Education Commission</strong>. That single fact decides the whole 'HEC route vs direct route' question."),
   ("h2", "The HEC route — the real route for Pakistani applicants"),
   ("p", "If you are a Pakistani or AJK national, your application has <strong>two mandatory halves</strong>. Half one: the Tempus application system, where you register, choose up to <strong>two study programmes</strong> in order of preference, and upload your documents before 15 January. Half two: the HEC scholarship portal, where you apply so that HEC can nominate you. HEC applies its own conditions on top of the Hungarian ones — including the <strong>HAT or USAT test with at least 50%</strong> (USAT for bachelor's and one-tier master's applicants, HAT for master's and PhD applicants). Miss either half and the application is disqualified; a perfect Tempus file with no HEC application behind it goes nowhere, and the reverse is equally true. One more timing warning, repeated every cycle because it keeps being true: a Sending Partner's own intake can close ahead of the central deadline, so file the HEC side early rather than in the final week."),
   ("h2", "The 'direct route' — who it is actually for"),
   ("p", "Students sometimes read that you can 'apply directly' for Stipendium Hungaricum and take it to mean the HEC half is optional. It is not — for Pakistanis. The direct-looking route exists in two narrower senses. First, applicants whose countries nominate through a different Sending Partner follow that partner's process instead of HEC's; the two-portal structure is the same, only the nominating authority changes. Second, Hungarian universities run their own admissions and other funding channels outside this programme entirely — self-funded places, university scholarships, other schemes — but those are not Stipendium Hungaricum, and none of this post's dates apply to them. If a consultant offers to file a 'direct' Stipendium Hungaricum application that skips HEC, they are offering to skip the step that makes your application valid."),
   ("h2", "What to do with the six weeks you have"),
   ("ul", [
     "<strong>This week:</strong> open both accounts — Tempus and HEC — and read HEC's call for this cycle in full; its conditions govern your file.",
     "<strong>Programme choice:</strong> pick your two programmes in a deliberate order. Your first preference is where your documents should be aimed; the second is a genuine alternative, not a random safety pick.",
     "<strong>Test score:</strong> confirm your HAT or USAT score meets HEC's 50% floor and is recorded where HEC will look for it.",
     "<strong>Documents:</strong> transcripts, degree, passport, medical and language documents as the call lists them — gathered once, used on both portals, identical in both.",
     "<strong>Submit early:</strong> aim to have both halves submitted days before 15 January. The deadline is 2:00 pm in Hungary, and 'I thought it was midnight' is an epitaph, not an excuse.",
   ]),
   ("p", "Stipendium Hungaricum rewards applicants who treat it as the two-body problem it is. The students who lose out are rarely the weakest — they are the ones who filed one excellent application and one missing one."),
   ("sp", "ScholarPath tracks the HEC-side requirements for Pakistani applicants across programmes like this one — see the listings and tools at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> before you open either portal."),
  ],
 ),
]

POSTS += [
 dict(
  slug="professor-acceptance-letter-csc-type-b-email-that-works",
  title="Professor acceptance letter for CSC Type B: the email that works",
  category="playbooks",
  date="2026-12-04",
  deadline="",
  deadline_label="",
  excerpt="Under CSC Type B you get one application and one university per year — which makes the professor's reply the hinge of the whole file. How to write the email that earns one.",
  tags=["CSC", "Type B", "acceptance letter", "professors", "playbook"],
  source_name="Campus China — China Scholarship Council application portal",
  source_url="https://www.campuschina.org",
  source_label="campuschina.org",
  blocks=[
   ("p", "Start with the rule that shapes everything else in this post: under the Chinese Government Scholarship's <strong>Type B</strong> route — the Chinese University Program — an applicant submits <strong>one Type B application in an academic year, naming one university</strong>. The university reviews its applicants and nominates its choices to the CSC. There is no spreading five Type B applications across five universities any more; older advice that tells you to do exactly that is describing a system that no longer exists. One application, one university — which means the work that used to go into five shallow applications now has to go into one deep one. And the deepest part of a postgraduate Type B file is the acceptance letter: written confirmation from a professor at that university that they are willing to supervise you."),
   ("h2", "Why the acceptance letter carries so much weight"),
   ("p", "For master's and especially PhD applicants, a supervisor acceptance letter or pre-admission confirmation tells the university three things at once. It tells them a member of their own faculty has read your work and staked their name on you. It tells them your research topic fits a real lab or research group, not just a course catalogue. And it tells the nomination committee that your file will not collapse later for want of a supervisor. Some universities ask for the letter formally; at others it is strongly recommended rather than compulsory. Either way, in a one-shot system, 'recommended' from the institution holding your only nomination is close enough to 'required' that the Wire desk treats it that way."),
   ("h2", "Before the email: do the research the professor can see"),
   ("p", "Professors delete generic emails in seconds, and they can tell. Before writing, read two or three of the professor's recent papers — actually read them, not just the titles. Note the specific method, dataset or question your own work connects to. Check that the professor is at a CSC-designated university and that the university's Type B intake covers your level and field; your single application will carry that university's agency number, so the choice of professor and the choice of university are the same decision. Shortlist several professors across a handful of universities, because approaching professors is research, not commitment — the commitment is the one CSC application you finally submit, and it should go where your strongest acceptance lives."),
   ("h2", "The email itself: structure that earns a reply"),
   ("ul", [
     "<strong>Subject line that does the triage for them:</strong> 'Prospective PhD student — CSC Type B 2027 — [your topic in five words]'. The professor should know the scheme, the year and the subject before opening it.",
     "<strong>Line one — who you are:</strong> your name, your current degree and institution, your field. No life story.",
     "<strong>The fit paragraph:</strong> name their paper, name the specific point in it your work builds on, and state your proposed research in two or three sentences. This paragraph is the whole email; everything else is packaging.",
     "<strong>The ask, stated plainly:</strong> you are applying for the Chinese Government Scholarship (Type B) at their university for the 2027 intake, and you are asking whether they would consider supervising you and providing an acceptance letter if your application proceeds.",
     "<strong>Attachments kept light:</strong> a one-to-two-page CV and a one-page research proposal. Not your entire document folder — that comes later, when they ask.",
     "<strong>A close that makes replying easy:</strong> one sentence inviting a short call or a reply with their conditions. Then stop writing.",
   ]),
   ("h2", "What happens after you send it"),
   ("p", "Send on a working day, in the professor's morning if you can judge it, and then wait. One polite follow-up after ten days to two weeks is professional; three is a warning sign about you. If a professor replies with questions about your proposal, answer them like the start of the supervision relationship — promptly, precisely, and with the document they asked for rather than the one you had ready. If a professor says yes, confirm the letter's format with the university's international office, because some universities want the letter on their own template or stamped by the college. And keep your parallel conversations honest: you may explore several universities before submitting, but once one university is moving to nominate you, withdraw cleanly from the others — committees talk, and a double nomination helps no one."),
   ("h2", "How Type B fits with Type A — use both doors"),
   ("p", "The Type B one-university limit applies to Type B. It does not close the other door: Pakistani students may also apply through <strong>Type A via HEC</strong> — the route whose 5 January 2027 deadline this Wire covers in its checklist post — in the same season. The two routes are reviewed through different channels, so a serious applicant for China in 2027 runs both: the HEC nomination file, and one carefully chosen Type B university where a professor already knows their name. That combination — not a scatter of Type B forms — is the strongest legal hand the current rules allow."),
   ("sp", "Working on the Type A side as well? ScholarPath's CSC coverage and planning tools for Pakistani students are at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> — and the Wire's own last-week checklist for the HEC route is the companion read to this post."),
  ],
 ),
 dict(
  slug="hec-attestation-step-by-step-fees-and-timing",
  title="HEC attestation: step-by-step, fees and timing",
  category="documents",
  date="2026-12-04",
  deadline="",
  deadline_label="",
  excerpt="Almost every foreign scholarship eventually asks for HEC-attested documents. The system is now fully online — here is the sequence, the current per-document fee, and how long to allow.",
  tags=["HEC", "attestation", "documents", "IBCC"],
  source_name="Higher Education Commission — Degree Attestation",
  source_url="https://www.hec.gov.pk",
  source_label="hec.gov.pk",
  blocks=[
   ("p", "Attestation is the deadline nobody puts on the poster. Scholarship portals ask for degrees and transcripts verified by the Higher Education Commission, embassies ask for them, foreign universities ask for them — and students discover the requirement a week before a closing date, when the process cannot be hurried to order. This post walks the current HEC attestation system end to end: what it covers, the order of steps, what it costs per document, and how much time to honestly allow. Read it in December, even if your deadline is in March — that is rather the point."),
   ("h2", "First, know which body attests what"),
   ("p", "Pakistan splits educational attestation by level, and sending a document to the wrong body is the classic first delay. <strong>HEC</strong> attests university-level qualifications — degrees, transcripts and detailed marks certificates, provisional certificates and equivalence letters, for qualifications of 14 years of education and above. <strong>Matric and Intermediate certificates are not HEC's</strong>: those belong to the <strong>IBCC</strong> (Inter Board Coordination Commission), which attests SSC and HSSC certificates after verification by the board that issued them. If a scholarship asks for your full record attested, you are probably dealing with both bodies, in parallel, on different portals."),
   ("h2", "The current HEC system: online, and no originals in the post"),
   ("p", "HEC has moved degree attestation to a fully online system through its e-services portal, issuing a digital e-attestation rather than the old physical stamp-and-ticket routine. The sequence, as HEC publishes it, runs like this:"),
   ("ul", [
     "<strong>Create your account</strong> on HEC's e-services portal and complete your profile with the exact particulars on your CNIC and degrees — spellings must match the documents, because the system verifies against them.",
     "<strong>Enter your education record</strong> and select the documents for attestation. A degree and its transcript are separate documents; count before you pay.",
     "<strong>HEC scrutiny and university verification:</strong> your application passes an initial check, and your university verifies your record — this is the stage whose speed you do not control, and the reason timing advice below is generous.",
     "<strong>Pay the fee</strong> using the consumer number the portal generates, through 1-Link (1-Bill) on your bank's app or internet banking. HEC states the application is not complete until the fee is paid and verified.",
     "<strong>Receive the e-attestation</strong> once verification completes, downloadable through your portal account.",
   ]),
   ("h2", "Fees: what HEC currently charges"),
   ("p", "HEC's degree attestation page currently lists a flat fee of <strong>Rs 3,000 per document</strong> — the same for a degree, a transcript, a provisional certificate or an equivalence letter. Worked examples: a bachelor's degree with its transcript is two documents, Rs 6,000; bachelor's and master's, each with degree and transcript, is four documents, Rs 12,000. Two cautions the Wire desk prints in bold. First, HEC states that a fee paid against a wrongly selected document is <strong>not refunded, adjusted or transferred</strong> — select carefully. Second, fees change: the figure above is what HEC's page showed when this post was checked on 4 December 2026, and the amount the portal itself calculates at payment is the final word. IBCC charges separately for school and intermediate certificates — its published fee is Rs 1,200 per original certificate on its standard appointment route — so budget for both bodies if your file needs both levels."),
   ("h2", "Timing: how long to actually allow"),
   ("p", "Recent guidance puts the full HEC cycle at roughly <strong>10 to 15 working days</strong>, split between your university's verification and HEC's own review. Treat that as the optimistic middle, not a promise: a slow university verification, a name mismatch between CNIC and degree, or a public-holiday cluster can each add days. The Wire's working rule is to <strong>start attestation four to six weeks before</strong> the first deadline that will ask for the documents. Note also what has disappeared: the old urgent walk-in counter routine belongs to the previous system, so do not build a plan around a same-day rescue that the current process does not offer. If an embassy or a foreign ministry attestation (MOFA) is also required for your destination, that is a further step after HEC — sequence it after, and give it its own days."),
   ("h2", "The mistakes that stall files"),
   ("ul", [
     "<strong>Name mismatch:</strong> your name spelled one way on the CNIC and another on the degree. Fix at the source first; attestation will not paper over it.",
     "<strong>Attesting photocopies of an unattested original:</strong> HEC attests copies only where the original itself is attested — originals first, always.",
     "<strong>Paying before checking:</strong> because a wrong selection is non-refundable, review the document list once more before paying the 1-Link bill.",
     "<strong>Starting at the deadline:</strong> attestation sits upstream of everything else. It is December work for January deadlines.",
   ]),
   ("sp", "ScholarPath keeps document checklists for the major scholarship routes Pakistani students apply to — see what each programme asks for at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a>, then run your attestation against that list."),
  ],
 ),
 dict(
  slug="fully-funded-scholarships-landing-calendar-2027",
  title="Fully funded scholarships landing calendar 2027",
  category="playbooks",
  date="2026-12-04",
  deadline="",
  deadline_label="",
  excerpt="The pillar post: the 2027 season laid out month by month for Pakistani and South Asian students — the confirmed closings first, then the windows to prepare for, each tied to its official portal.",
  tags=["calendar", "2027", "fully funded", "pillar"],
  source_name="Programme portals linked per entry — HEC, CSC, Tempus, YTB, Commonwealth Scholarship Commission",
  source_url="https://scholarship.hec.gov.pk",
  source_label="scholarship.hec.gov.pk",
  blocks=[
   ("p", "Scholarship seasons are lost in two ways: missing a deadline you never knew about, and meeting a deadline with documents that were started too late. This calendar exists to prevent both. It lays out the 2027 cycle for Pakistani and South Asian students the way the Wire desk watches it — the confirmed, dated closings first and in detail, then the recurring annual windows that a prepared student should be ready for, clearly labelled as windows to confirm on the official portal rather than as fixed dates. Keep it open next to your documents folder all year."),
   ("h2", "December 2026 — the season is already running"),
   ("p", "<strong>Commonwealth Shared Scholarships closed 8 December 2026 at 16:00 GMT</strong> (9:00 pm in Pakistan) — taught master's courses at participating UK universities, for candidates who meet the degree standard and genuinely cannot fund UK study themselves. That was the first hard wall of the season, and it arrived before most students had finished their autumn exams. The lesson the Wire draws from it every year: the cycle does not start in January. It started in November, when this call opened — and the applicants submitting calmly this week are the ones who treated November as a working month."),
   ("h2", "January 2027 — the double wall"),
   ("p", "Two of the largest fully funded routes for Pakistanis close ten days apart. <strong>CSC via HEC closes 5 January 2027 at 4:00 pm PKT</strong>: 61 Chinese Government Scholarship seats across bachelor's, master's and PhD, two portals (HEC and campuschina.org, Type A, agency number 5861), and a HAT or USAT score of at least 50 out of 100 standing behind the file. <strong>Stipendium Hungaricum closes 15 January 2027 at 2:00 pm CET</strong>: Hungary's flagship programme, again two halves — the Tempus application system and, for Pakistanis, the HEC portal as Sending Partner, with the same HAT/USAT floor. A student applying to both — and many should — is really running one document set through two competitions, which is why December is for gathering and attesting, not for writing first drafts."),
   ("h2", "Late January to February 2027 — Türkiye's short window"),
   ("p", "<strong>Türkiye Burslari</strong>, the Turkish Government's fully funded scholarship, runs the shortest major window of the year: applications are received through its online system (TBBS) from <strong>10 January to 20 February</strong> each year, covering tuition, a monthly stipend, accommodation, health insurance, a Turkish language year and flights. Because the window overlaps the January wall, the practical move is to prepare the Türkiye file in December alongside the others and submit it in the quieter days after 15 January — not to discover it on 19 February. Confirm the 2027 round's announcement on turkiyeburslari.gov.tr when it appears; the dates above are the programme's standing annual window."),
   ("h2", "Spring 2027 — university-route season"),
   ("p", "As the big government windows close, the calendar changes character. <strong>CSC Type B</strong> university deadlines run through the early months of the year on each Chinese university's own calendar — this is the season of professor emails, pre-admission letters and the single Type B application this Wire's playbook post is built around. University-funded and faculty-level awards across Europe and Asia follow their own institutional calendars in the same months. The Wire's advice for spring is structural: keep a live list of the specific universities in your field, with their own deadlines, because there is no single spring deadline to circle — there are forty small ones."),
   ("h2", "The rest of the year — how to use the quiet months"),
   ("ul", [
     "<strong>Results season:</strong> the January competitions announce through spring and summer. Keep your email, phone and portal accounts active and consistent — offers are lost to dead inboxes.",
     "<strong>Attestation and documents:</strong> the quiet months are when HEC attestation, IBCC attestation, passport renewal and English-test bookings should happen — everything the next December will demand at short notice.",
     "<strong>Next cycle's openings:</strong> the major calls reopen in the autumn. Commonwealth Shared opened on 10 November 2026 this cycle; a student who notes that pattern is ready a full month before the crowd.",
     "<strong>The standing rule:</strong> every date in this calendar should be re-confirmed on its official portal before you plan travel, resign a job, or pay anyone anything. Dates move; portals are the truth.",
   ]),
   ("h2", "How the Wire will cover the year"),
   ("p", "This calendar is the map; the Wire's deadline posts are the turn-by-turn directions. Each confirmed closing gets its own dated post with the official source linked and the checked-on date printed on it — the Commonwealth, CSC and Hungary posts in this launch set are the first three. When a programme announces a date change, the change is the news, and the Wire will say so plainly. If you read one thing into your own diary from this page, make it this: <strong>documents in the quiet months, applications in the loud ones</strong>."),
   ("sp", "For programme-by-programme requirements, eligibility checkers and application tools for Pakistani students, the Wire's sister desk is <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> — the calendar tells you when; ScholarPath helps you work out how."),
  ],
 ),
]

POSTS += [
 dict(
  slug="commonwealth-shared-final-72-hours-checklist",
  title="Commonwealth Shared: the final-72-hours checklist",
  category="deadlines",
  date="2026-12-04",
  deadline="2026-12-08",
  deadline_label="Commonwealth Shared Scholarships — closes 8 Dec 2026, 16:00 GMT",
  excerpt="Closed 8 December 2026. The final-72-hours checklist, kept as the record of what had to be inside CSC Central before the 16:00 GMT shut.",
  tags=["Commonwealth", "UK", "masters", "deadline", "checklist"],
  source_name="Commonwealth Scholarship Commission in the UK — Commonwealth Shared Scholarships",
  source_url="https://cscuk.fcdo.gov.uk/scholarships/commonwealth-shared-scholarships-applications/",
  source_label="cscuk.fcdo.gov.uk",
  blocks=[
   ("p", "The Wire desk re-checked the Commonwealth Scholarship Commission's own page today, 4 December, and the date in our earlier post stands confirmed word for word: <strong>applications for Commonwealth Shared Scholarships 2027/28 close at 16:00 GMT on Tuesday 8 December 2026</strong>. That is <strong>9:00 pm Pakistan time</strong> the same evening. If you are reading this on the day it was published, you have roughly 72 hours — less by the time most people find it. This post is not about whether to apply; our earlier post ran that eligibility test honestly. This one assumes you are applying, and it is about the mechanical finish: what has to be inside CSC Central before the door shuts, in what form, and the three or four things that quietly disqualify finished-looking applications every year."),
   ("h2", "What must be uploaded — the Commission's own list"),
   ("p", "The CSC states that applications without the full supporting documentation by the closing date are <strong>considered ineligible</strong> — not 'considered weaker', ineligible. The required uploads are:"),
   ("ul", [
     "<strong>Proof of citizenship or refugee status</strong> in an eligible Commonwealth country — a copy of a valid passport (or national ID card) showing your photograph, date of birth and country of citizenship.",
     "<strong>Full transcripts of ALL higher education qualifications</strong>, including to-date transcripts for any course you are currently studying. The Commission is explicit: where transcripts are missing or do not include all pages, the application is ineligible. Certified translations are required for anything not in English.",
     "<strong>References from at least two individuals</strong>, in PDF format, signed, and either on institutional letterhead or an email clearly showing the sender's details — uploaded to CSC Central as part of your application.",
   ]),
   ("p", "The form itself also asks for your full qualification history, up to 10 publications and prizes, your employment history and how it supports the programme, and the names and positions of <strong>three referees</strong> — one of whom should be a current employer, if you have one. Note the distinction the Commission draws: three referees are named in the form; reference documents from at least two of them must be in the system as PDFs."),
   ("h2", "The reference trap: your referees upload nothing"),
   ("p", "This is the single most dangerous misunderstanding in the final 72 hours. Under this scheme, <strong>you</strong> collect the references from your referees and <strong>you</strong> upload them. The CSC states it is 'unable to accept references any other way or after this date' — a referee emailing a reference to the Commission on 9 December, however glowing, does not exist as far as your application is concerned. So the last-72-hours move is not writing; it is chasing. If a reference is still 'being prepared' by a professor, that is now the emergency, ahead of every other part of the form. Send the referee the Commission's own guidance points — how long they have known you, your analytical capability, original thought, motivation, strengths and weaknesses, and your potential to impact development in your home country — because a reference that speaks to the actual criteria is worth more than a longer one that does not."),
   ("h2", "System survival rules — published by the CSC itself"),
   ("ul", [
     "<strong>Use the save function constantly.</strong> Refreshing the browser window exits the form and loses unsaved data. Use the system's own back buttons, not the browser's.",
     "<strong>Draft your answers outside the system</strong>, finalise them, then paste them in — this is the Commission's own published advice, and it is how you survive a busy portal.",
     "<strong>Two-factor authentication is required at every login</strong> — keep the phone or second email account it is tied to within reach for the whole 72 hours.",
     "<strong>Applications cannot be edited after submitting.</strong> There is no submit-now-fix-later. Proofread in the summary before the final click, and print or save that summary page as your copy.",
     "<strong>Keep your Application Reference Number email safe</strong> — the reference and passcode in it are how you view a submitted application afterwards, and they are case-sensitive.",
     "<strong>The system will be very busy.</strong> The CSC warns of this itself and advises submitting as early as possible. A submission completed on Sunday is worth more than a perfect one attempted at 8:45 pm on Tuesday.",
   ]),
   ("h2", "The second application, one more time"),
   ("p", "The scholarship application is not the university application. You must also apply for, and secure admission to, the approved course at the participating university through its own admissions route — and universities set their own course deadlines, which may be this same week. You may apply for more than one approved course and more than one university, though you can accept only one Shared Scholarship offer. Universities make their selections and nominate candidates to the CSC in <strong>March 2027</strong> — so after Tuesday, the wait is measured in months, and the file you are finishing now is the whole of your case."),
   ("h2", "The 72 hours, planned"),
   ("p", "<strong>Today:</strong> references — collect both PDFs or escalate politely, now, in the morning, not the evening. Transcripts — check every page of every qualification is scanned and legible. <strong>Tomorrow:</strong> the form itself, drafted offline first — development-impact answers, study plan, career plans for the five years after the scholarship and beyond; this scheme funds study that benefits your home country, and selectors read those sections as the heart of the file. <strong>Deadline day:</strong> final check against the document list, submit by the afternoon Pakistan time, save the summary. 9:00 pm is a wall, not a target."),
   ("sp", "Running this alongside the January deadlines? ScholarPath's listings and planning tools for Pakistani students are at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> — and this Wire's CSC via HEC checklist covers the 5 January wall that follows this one."),
  ],
 ),
 dict(
  slug="gates-cambridge-december-round-8-december-2026-who-applies",
  title="Gates Cambridge 8 December 2026: who must apply by the December round",
  category="deadlines",
  date="2026-12-04",
  deadline="2026-12-08",
  deadline_label="Gates Cambridge (December-course round) — closes 8 Dec 2026, 11:59 pm UK time",
  excerpt="Gates Cambridge has no single deadline: for 2027 entry your course sets it — 8 December 2026 or 6 January 2027, 11:59 pm UK time. Who is in the December group, what the award covers in full, and how to find your date.",
  tags=["Gates Cambridge", "Cambridge", "UK", "fully funded", "deadline"],
  source_name="Gates Cambridge Trust — How to apply / application timeline",
  source_url="https://www.gatescambridge.org/apply/how-to-apply/",
  source_label="gatescambridge.org",
  blocks=[
   ("p", "Gates Cambridge is the University of Cambridge's flagship international scholarship — a full-cost award for postgraduate study, open to citizens of any country outside the UK. It is also the deadline most often mis-stated on the internet, because there is no single Gates Cambridge deadline. For entry in 2027/28, the Trust runs two rounds. The first, for <strong>US citizens resident in the United States</strong>, closed on <strong>14 October 2026</strong> — if that describes you and you missed it, this cycle is over, and no December submission can substitute. Everyone else — every other nationality, and US citizens living or studying outside the US — applies in the second round, and in that round <strong>your course sets your deadline: either Tuesday 8 December 2026 or Wednesday 6 January 2027, at 11:59 pm UK time</strong>. For a Pakistani applicant, 8 December is 4:59 am on 9 December at home — which means, in practice, your deadline day is 8 December."),
   ("h2", "Finding your date — the only method that works"),
   ("p", "Open your course in the University of Cambridge's <strong>Course Directory</strong> and read its <strong>Course Funding Deadline</strong>. That is your Gates Cambridge deadline — 8 December or 6 January, printed on the course page. One trap sits on top of it: if your course's <strong>application deadline</strong> is earlier than its funding deadline, the entire application — course sections, funding section, references, everything — is due by the earlier date. The Trust's guidance names the PhD in Law and the MLitt as courses where this commonly happens. Do not learn your course's dates from a blog, including this one: learn them from the Course Directory page for your exact course, this week."),
   ("h2", "What the award actually covers — it is fully funded"),
   ("p", "ScholarPath's records class this award as fully funded, and the Trust's own description supports it. A Gates Cambridge Scholarship covers the <strong>full University Composition Fee</strong> at the rate that applies to you, a <strong>maintenance allowance of £23,152 for 12 months at the 2026-27 rate</strong> for a single student (PhD scholars are funded for up to four years), <strong>one economy return airfare</strong>, and the <strong>inbound visa costs and Immigration Health Surcharge</strong>. On top of the core award, scholars can apply for discretionary funding the Trust lists separately — an allowance for dependent children, academic development funding for conferences and courses, fieldwork maintenance, and hardship support. When this Wire calls an award fully funded, this is the standard it has to meet: tuition and living costs covered, not a partial discount wearing a bigger name."),
   ("h2", "One application — there is no separate Gates form"),
   ("p", "You apply for the course, a College place and funding in <strong>one combined application</strong> through the University's Graduate Application Portal. Inside the funding section you complete the Gates Cambridge part, which asks <strong>four short questions</strong>, each matched to a selection criterion — your commitment to improving the lives of others, your leadership capacity, your intellectual ability, and the fit between you, your course and Cambridge. You also need a <strong>Gates-specific reference</strong> in addition to the academic references your course requires — referees write to the deadline too, so the 8 December date belongs to them as much as to you. Everything, references included, must be submitted by 11:59 pm UK time on your course's date."),
   ("h2", "Who cannot use this award"),
   ("p", "The Trust does not consider applications for undergraduate degrees, and a list of professional and taught courses is excluded — among them the <strong>MBA, the Master of Finance (MFin), the PGCE and MASt courses</strong>. If your intended course is on the excluded list, the December date is not yours and Cambridge's other funding competitions are where to look. Eligible study is a full-time PhD, an MLitt, or most one-year postgraduate courses."),
   ("h2", "After the deadline — the published timeline"),
   ("ul", [
     "<strong>December 2026 to February 2027:</strong> departments rank applicants.",
     "<strong>By 8 March 2027:</strong> all applicants in this round are notified whether they are shortlisted for interview.",
     "<strong>22–23 March 2027:</strong> selection panels meet and interview.",
     "<strong>By early April 2027:</strong> scholarship offers are made — and must be accepted <strong>within 72 hours</strong>. An offer missed because an inbox went unchecked for a long weekend is a real way to lose this award.",
   ]),
   ("p", "The practical order of work for a December-course applicant is therefore short and unforgiving: confirm the course's funding deadline in the Directory today, confirm the Gates section and the Gates reference are moving, and treat this weekend as the working deadline. January-course applicants have the same tasks with four more weeks to do them in — and a harder crowd to stand out from, because the January round carries everyone who planned ahead."),
   ("sp", "ScholarPath holds the verified Gates Cambridge record — funding breakdown, deadlines and eligibility — for Pakistani applicants at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a>. Check your course against it before the weekend."),
  ],
 ),
]

POSTS += [
 dict(
  slug="politecnico-di-milano-merit-scholarships-closing-15-december-2026",
  title="Politecnico di Milano merit scholarships closing 15 December 2026",
  category="deadlines",
  date="2026-12-04",
  deadline="2026-12-15",
  deadline_label="Politecnico di Milano Merit Call 2027-28 — closes 15 Dec 2026, 12:00 noon Italian time",
  excerpt="64 merit awards for 2027-28 — every one with a full tuition waiver, the top tier worth €10,000 a year on top. The scholarship form closes at noon Italian time on 15 December. But the gate that decides eligibility closed on 1 December — read which side of it you are on.",
  tags=["Politecnico di Milano", "Italy", "merit", "deadline"],
  source_name="Politecnico di Milano — Call for Applications, Merit-Based International Scholarships a.y. 2027-2028",
  source_url="https://www.polimi.it/fileadmin/user_upload/futuri_studenti/borse-di-studio/Merit_Based_Call_For_Applications_a.y._2027-2028.pdf",
  source_label="polimi.it",
  blocks=[
   ("p", "Politecnico di Milano — PoliMi, Italy's best-known technical university — runs its Merit-Based International Scholarships for the 2027-28 academic year under a formal published call, and the Wire desk has read that call end to end. The headline numbers: <strong>64 scholarships</strong> for international students entering the first year of an English-taught Master of Science, <strong>every one of them including a full tuition fee waiver</strong>, and a scholarship application form that closes at <strong>12:00 noon Italian time on 15 December 2026</strong> — 4:00 pm the same day in Pakistan. Note the shape of that deadline: noon, not midnight. But before the closing date, this call has a prior gate that decides who is even allowed to compete — and it closed three days before this post was published. Both facts matter; most coverage prints only the first."),
   ("h2", "The gate that already closed: the 1 December admission rule"),
   ("p", "Article 2 of the call is blunt: only international students who <strong>submitted their admission application</strong> to the first year of an English-taught MSc <strong>and paid the application fee between 1 October 2026 and 1 December 2026</strong> are eligible to take part in this call. No late admission application can repair it — the call admits no other route, and applications sent by any method other than the Online Services path it names are disqualified. So the honest first paragraph of any advice on this scholarship is a sorting question. <strong>If you applied for admission and paid the fee by 1 December:</strong> the rest of this post is your finish line, and it is short. <strong>If you did not:</strong> this call is not yours, whatever your grades — PoliMi runs this competition annually, and your correct move is to build for the next cycle rather than pay anyone who promises a way around a published rule."),
   ("h2", "What closes on 15 December — and exactly how"),
   ("p", "For those inside the gate, what remains is one form. The scholarship application is submitted through <strong>PoliMi Online Services</strong>, following the path the call prints: <em>Benefits and Agreements &gt; Economic benefits &gt; Scholarships for International Master of Science Students a.y. 2027-2028</em>. It has been open since 1 October and it closes at <strong>12:00 noon (Italian time) on 15 December 2026</strong>. There is no second channel and no late window. A form attempted at 1:00 pm Italian time is not a late application; it is no application."),
   ("h2", "The 64 awards — tiers, amounts and campuses"),
   ("ul", [
     "<strong>10 Platinum Scholarships — Milan:</strong> tuition waiver plus <strong>€10,000 gross</strong> for the year, paid in two €5,000 instalments (the second after you have taken at least two exams in the first semester).",
     "<strong>18 Gold Scholarships — Milan:</strong> tuition waiver plus <strong>€8,000 gross</strong>, in two €4,000 instalments (the second after at least one exam).",
     "<strong>16 Gold Piacenza Campus Scholarships:</strong> tuition waiver plus <strong>€5,000 gross</strong> — for named Piacenza programmes only: Sustainable Architecture and Landscape Design, Landscape Architecture – Land Landscape Heritage, and Energy Engineering (Renewables and Environmental Sustainability).",
     "<strong>10 Bronze Piacenza Campus Scholarships:</strong> tuition waiver plus <strong>€2,500 gross</strong> in a single instalment — for Mechanical Engineering (Mechatronics for Manufacturing) at Piacenza.",
     "<strong>10 Silver Scholarships — Cremona, Lecco, Mantova and Piacenza:</strong> the tuition waiver itself for the year, without the cash allowance.",
   ]),
   ("p", "Every tier waives tuition for the year of assignment; winners pay only an administrative fee of <strong>approximately €190</strong> to accept. Platinum and Gold (Milan) are open to applicants to any English-taught MSc at the Milano Leonardo or Milano Bovisa campuses; the Piacenza and Silver tiers are tied to their campuses and, where the call names them, to specific programmes — your campus choice in the admission application has already decided which tiers you are competing for."),
   ("h2", "How the merit award actually works"),
   ("p", "This is a genuine merit competition, judged by a <strong>Commission appointed for the purpose</strong> — and the Commission applies a filter students often miss: it considers <strong>only applicants who have been admitted to the programme, have accepted the outcome of their admission application, and have uploaded a valid language certificate verified by the International Students Office</strong>. A scholarship form without an accepted admission behind it is not judged at all. Within that pool, the call states the Commission weighs merit criteria alongside geographic origin, gender balance and age — and gives priority to candidates from countries affected by war or civil conflict; in a tie, the younger candidate wins. Results are emailed to the address on your admission application <strong>within three to four months of the deadline</strong>. Winners accept by paying the ~€190 administrative fee within the deadline in the award email — miss it, and the scholarship counts as not accepted. Renewal for the second year is earned, not automatic: by 10 August 2028 your grade-points (grades × ECTS) must reach <strong>1,000 for Platinum, 700 for the other tiers</strong>. One more rule with teeth: the award is <strong>incompatible with other scholarships</strong> from PoliMi or other bodies — if you are offered two, you must choose within ten days, in writing, or all benefits are suspended."),
   ("h2", "Your eleven days, if you are inside the gate"),
   ("ul", [
     "<strong>Confirm the gate:</strong> admission application submitted and fee paid inside 1 October – 1 December 2026. If this fails, stop here — see the paragraph above.",
     "<strong>Accept the admission outcome</strong> in the system, if you have not already — the Commission judges only accepted admissions.",
     "<strong>Upload your English/language certificate</strong> on the admission platform if it is still outstanding; an unverified certificate keeps you out of the judged pool.",
     "<strong>Submit the scholarship form</strong> via the Online Services path above — days before 15 December, not at noon on it.",
   ]),
   ("sp", "ScholarPath's verified record for the Politecnico di Milano merit route — closing date and how the award works — is at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a>, alongside the other Italian routes Pakistani students apply to."),
  ],
 ),
 dict(
  slug="csc-via-hec-two-portal-trap-both-portals-5-january-2027",
  title="CSC via HEC: the two-portal trap, explained in full",
  category="deadlines",
  date="2026-12-04",
  deadline="2027-01-05",
  deadline_label="CSC via HEC (Type A) — both portals close 5 Jan 2027, 4:00 pm PKT",
  excerpt="One scholarship, two portals, and a failure mode that removes strong candidates every year: a submitted HEC application with no CSC file behind it — or the reverse. The complete mechanics of both portals, the agency number, and how to check you are really in.",
  tags=["CSC", "China", "HEC", "Type A", "agency 5861", "deadline"],
  source_name="HEC — Chinese Government Scholarship Program 2027-28",
  source_url="https://scholarship.hec.gov.pk",
  source_label="scholarship.hec.gov.pk",
  blocks=[
   ("p", "This is the post the Wire desk would save if it could save only one this season. The Chinese Government Scholarship through HEC — 61 seats for Pakistani and AJK nationals for 2027-28: 25 bachelor's, 21 master's, 15 PhD, covering tuition, university accommodation, medical insurance and a monthly stipend, with airfare not covered — is the largest single fully funded competition most of our readers will enter this winter. It closes on <strong>5 January 2027 at 4:00 pm Pakistan time</strong>. And it has a structural trap built into it that has nothing to do with grades, essays or test scores: <strong>the application exists in two separate portals, run by two separate organisations, and it counts only if it is submitted in both</strong>. Every cycle, candidates with strong files remove themselves by completing one portal beautifully and the other not at all. This post is the complete mechanics — what each portal is, what each one decides, and how to verify, today, that you are genuinely in the competition."),
   ("h2", "Why there are two portals at all"),
   ("p", "Type A is the <strong>bilateral route</strong>: the scholarship is China's, but the candidates from Pakistan are <strong>nominated by Pakistan</strong>. The China Scholarship Council (CSC) owns the scholarship and the final award process; the Higher Education Commission (HEC) is the nominating agency for Pakistan. Each side therefore runs its own system. HEC's portal is where Pakistan builds the pool it will nominate from. The CSC's portal, campuschina.org, is where your actual scholarship application — programme category, university choices, study plan — lives. Neither organisation reads the other's portal. HEC cannot nominate a file it cannot see, and CSC cannot award a scholarship to a nomination that never arrives. The two portals are not two copies of one form; they are the two halves of one application, held by two different institutions."),
   ("h2", "Portal one: HEC — where nominations come from"),
   ("ul", [
     "<strong>Where:</strong> HEC's scholarship portal, under the Chinese Government Scholarship Program 2027-28 call.",
     "<strong>What you do:</strong> build your profile, enter your qualifications and test score, upload your documents, and apply under the call.",
     "<strong>The status that matters:</strong> HEC has stated it considers only applications marked <strong>Submitted</strong>. A profile that is 100% complete but still in draft is, to HEC, indistinguishable from never having started.",
     "<strong>The score behind it:</strong> a valid <strong>HAT</strong> (master's and PhD) or <strong>USAT</strong> (bachelor's) score of at least <strong>50 out of 100</strong>, recorded on your profile. Test registration for this round closed on 22 November 2026 — in the final month, the question is whether the score you hold is valid and visible, not whether you can still sit the test. Bachelor's applicants should also check the CSCA requirement HEC has made mandatory for undergraduates.",
   ]),
   ("h2", "Portal two: CSC — where the scholarship application lives"),
   ("ul", [
     "<strong>Where:</strong> campuschina.org, the CSC's application system.",
     "<strong>The two fields that decide your route:</strong> Program Category <strong>Type A</strong>, and Agency Number <strong>5861</strong> — HEC's agency number. Enter a different agency number, or apply under Type B here, and your file routes to a different competition than the one HEC is nominating for.",
     "<strong>What you do:</strong> complete the application form, name your Chinese university choices — institutions that host CSC students in your field at your level — and upload your study plan or research proposal and supporting documents.",
     "<strong>The status that matters:</strong> a completed, submitted application on the CSC side, matching the identity and qualifications on your HEC file.",
   ]),
   ("h2", "The three ways the trap actually springs"),
   ("p", "<strong>One: the HEC-only applicant.</strong> Submitted on HEC, never opened campuschina.org. HEC can nominate them — but there is no scholarship application on the CSC side for the nomination to attach to. <strong>Two: the CSC-only applicant.</strong> A polished campuschina application under Type A with agency 5861, but no HEC submission. The file sits in the CSC system belonging to a nominating agency that has never seen it; HEC's nomination list is built from its own portal, and this candidate is not on it. <strong>Three: the mismatched pair.</strong> Both portals submitted — but the name spelled differently across them, a degree entered on one side and not the other, a passport number that does not match. Two files that cannot be confidently joined are treated, at each stage, with the suspicion they deserve. The fix for all three is the same habit: whatever you enter on one portal, you mirror on the other, character for character."),
   ("h2", "The ten-minute verification — do it today, not on 4 January"),
   ("ul", [
     "<strong>HEC side:</strong> log in and read the status word on your application. It must say Submitted. Screenshot it.",
     "<strong>CSC side:</strong> log in at campuschina.org and confirm the application is complete and submitted, with Program Category Type A and Agency Number 5861 shown correctly. Screenshot it.",
     "<strong>Cross-check:</strong> name, date of birth, passport/CNIC details, qualifications and test score — identical on both. Fix mismatches now, while both portals still accept edits.",
     "<strong>Documents:</strong> the same set uploaded on both sides, and the study plan or research proposal present on the CSC side.",
     "<strong>Keep both confirmations</strong> with your documents folder. If anything is ever queried, these two screenshots are your evidence of a complete application.",
   ]),
   ("h2", "If you have only done one portal so far"),
   ("p", "Then you are not behind — you are half done, with a month to finish, which is a better position than most. The remaining portal is a day's work, not a week's: the documents, scores and details from the first are exactly what the second asks for. Do it this week, while the CSCA and test-score questions can still be resolved and while neither portal is under deadline load. What you must not do is what the trap counts on: assume that the portal you finished was 'the application' and the other is a formality to glance at later. In this competition the formality <em>is</em> the application, in both directions."),
   ("h2", "The last month, sequenced"),
   ("p", "December is for the verification above and for the study plan — written for the programme you actually named, checked against the university's own description. The first days of January are for a final status check on both portals, not for first submissions: treat <strong>3 January</strong> as your working deadline and keep 4 and 5 January as repair time. After the 5 January, 4:00 pm wall, HEC nominates from the submitted pool; nomination is not the award — CSC and the universities complete their side of the process — so keep the phone number and email on both applications active and identical. And while you wait, the season continues: Stipendium Hungaricum closes on 15 January on the same two-halves logic, and most of this document set carries straight over."),
   ("sp", "ScholarPath's CSC coverage for Pakistani students — the HEC-side requirements, deadlines and planning tools — is at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a>. The Wire's shorter last-week checklist is the companion to this post; this one is the full mechanics."),
  ],
 ),
]

POSTS += [
 dict(
  slug="scholarship-age-limits-by-programme-one-table",
  title="Scholarship age limits by programme, in one table",
  category="playbooks",
  date="2026-12-05",
  deadline="",
  deadline_label="",
  excerpt="Age limits are the eligibility rule students check last and lose on first. The Wire checked the official eligibility pages today: CSC, Türkiye Burslari and Stipendium Hungaricum side by side — plus the two programmes on this Wire that publish no age limit at all.",
  tags=["age limits", "eligibility", "CSC", "Türkiye Burslari", "Stipendium Hungaricum"],
  source_name="China Scholarship Council — Chinese Government Scholarship eligibility (via campuschina.org); Türkiye Scholarships criteria (turkiyeburslari.gov.tr); Stipendium Hungaricum call (stipendiumhungaricum.hu)",
  source_url="https://www.campuschina.org",
  source_label="campuschina.org",
  blocks=[
   ("p", "Every cycle, students spend weeks on essays for programmes whose age rule removed them before a human ever opened the file. Age limits are not advice or guidance — they are screens, applied mechanically, and no statement of purpose argues with them. So the Wire desk checked the official eligibility pages of the programmes this site covers, today, 5 December 2026, and put the verified limits in one table. Where a programme publishes no age limit, this post says exactly that — because a limit invented by a listicle is its own kind of misinformation."),
   ("h2", "The verified table"),
   ("table", (["Programme", "Bachelor's", "Master's", "PhD"], [
     ["<strong>Chinese Government Scholarship (CSC)</strong> — China", "Under 25", "Under 35", "Under 40"],
     ["<strong>Türkiye Burslari</strong> — Türkiye", "Under 21", "Under 30", "Under 35"],
     ["<strong>Stipendium Hungaricum</strong> — Hungary", "18 or over by 31 Aug 2027 — no upper limit stated", "18 or over by 31 Aug 2027 — no upper limit stated", "18 or over by 31 Aug 2027 — no upper limit stated"],
   ])),
   ("h2", "How to read each line"),
   ("p", "<strong>CSC (China).</strong> The China Scholarship Council's published eligibility sets the ceiling by level: a high-school graduate under 25 for undergraduate programmes, a bachelor's holder under 35 for master's, and a master's holder under 40 for doctoral study. These limits apply across the CSC routes Pakistani students use — the Type A file through HEC (agency number 5861, closing 5 January 2027) and the single Type B university application alike. If you turn 35 before applying for a master's, the CSC door is closed regardless of your HAT score; plan around Türkiye or Hungary instead, while their windows fit."),
   ("p", "<strong>Türkiye Burslari.</strong> Türkiye Scholarships publishes the tightest limits on this page: under 21 for undergraduate, under 30 for master's and under 35 for PhD programmes, checked as part of the programme's basic criteria before expert review. The same official criteria set minimum academic achievement — 70% for bachelor's applicants, 75% for master's and PhD, 90% for health sciences (medicine, dentistry, pharmacy). The application window is the standing annual one, 10 January to 20 February through the TBBS system — which makes December the month to check your date of birth against the table, not February."),
   ("p", "<strong>Stipendium Hungaricum.</strong> Hungary's programme runs the opposite way: its call sets a floor, not a ceiling. Applicants must be at least 18 years old by 31 August of the year studies begin — 31 August 2027 for this cycle — and the call states no upper age limit. For an older master's or PhD candidate who has aged out of the CSC and Türkiye screens, this is a genuine, published difference, not a loophole: the competition is decided by nomination through HEC as Sending Partner and the HAT or USAT floor of 50%, not by age."),
   ("h2", "The programmes with no published age limit"),
   ("p", "Two programmes covered by this Wire publish <strong>no age limit</strong> in their eligibility conditions, and the Wire prints that as a finding, not a gap. <strong>Commonwealth Shared Scholarships</strong> list citizenship, the degree standard (upper second class or equivalent route), financial need, availability to start in September/October 2027 and the high-income-country rule — no age line. <strong>Gates Cambridge</strong> sets its test by citizenship outside the UK, an eligible postgraduate course and its four selection criteria — again, no age line. If a consultancy page quotes you an age limit for either programme, ask for the official page it came from. The Wire could not find one, on the official pages, today."),
   ("h2", "What to do with this table"),
   ("ul", [
     "<strong>Check yourself first, documents second.</strong> Run your date of birth down the table before you spend a rupee on attestation or a week on an essay.",
     "<strong>Re-route, don't despair.</strong> Aging out of one programme usually leaves another open — the January season (CSC 5 January, Stipendium Hungaricum 15 January, Türkiye's window opening 10 January) is three different age policies running at once.",
     "<strong>Re-check each cycle.</strong> Limits are republished with each call. The figures above are what the official pages stated when checked on 5 December 2026; the call for the cycle you actually apply in is the final word.",
   ]),
   ("sp", "ScholarPath's programme listings for Pakistani students carry the eligibility logic route by route — check yours at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> before you commit to a programme whose screen you cannot pass."),
  ],
 ),
 dict(
  slug="cgpa-3-0-to-3-5-fully-funded-routes-still-open",
  title="CGPA 3.0–3.5: which fully funded routes stay open",
  category="playbooks",
  date="2026-12-05",
  deadline="",
  deadline_label="",
  excerpt="A CGPA between 3.0 and 3.5 closes some doors — the Wire will name them — but the biggest January routes for Pakistani students screen on published tests and percentages, not on a CGPA cutoff. Here is the honest map, programme by programme.",
  tags=["CGPA", "eligibility", "CSC", "Stipendium Hungaricum", "Türkiye Burslari", "playbook"],
  source_name="HEC — Chinese Government Scholarship Program 2027-28; Türkiye Scholarships criteria",
  source_url="https://scholarship.hec.gov.pk",
  source_label="scholarship.hec.gov.pk",
  blocks=[
   ("p", "This is the question the Wire desk hears in every scholarship group, usually phrased as a verdict on the student: 'my CGPA is 3.2 — is anything fully funded still open to me?' The honest answer is that CGPA is one screen among several, and for the largest routes Pakistani students apply to this winter, it is not the screen the official calls lead with. What follows is programme by programme, taken only from the published conditions the Wire has verified — including the one major programme where a mid-range CGPA genuinely is a problem, because a playbook that hides the bad news is not a playbook."),
   ("h2", "CSC via HEC (China) — the published gate is the test, not a CGPA line"),
   ("p", "HEC's call for the Chinese Government Scholarship 2027-28 — 61 seats, closing 5 January 2027 — puts its stated screen on the <strong>HAT or USAT score: at least 50 out of 100</strong>, alongside nationality, the completed degree for your level, and the CSC's age limits (under 35 for master's, under 40 for PhD). The call's published conditions do not set a CGPA cutoff for nomination. That does not make grades irrelevant — HEC nominates from a competitive pool and universities read transcripts — but it means a 3.0–3.5 candidate is <strong>in the competition on the published rules</strong>, and the variable they can still move this month is the file itself: a study plan written for the named programme, documents that match across both portals, and a valid test score already on record."),
   ("h2", "Stipendium Hungaricum (Hungary) — same test floor, no age ceiling"),
   ("p", "The Hungarian route runs through the same HEC machinery: nomination by HEC as Sending Partner, with the <strong>HAT or USAT floor of 50%</strong> on the HEC side, and the Tempus application with two programme choices by 15 January 2027. The programme's call sets no upper age limit, and the selection that follows nomination sits with the Hungarian universities and their own admission judgements on your record as a whole. For a mid-CGPA applicant, the practical read is the same as CSC: you are not screened out by a published CGPA line; you are competing, and programme choice — picking fields and universities where your record is genuinely strong — is where the competition is won or lost."),
   ("h2", "Türkiye Burslari — percentages, published plainly"),
   ("p", "Türkiye Scholarships is the one January-season programme that publishes a hard academic floor, and it publishes it in <strong>percentages, not CGPA</strong>: minimum academic achievement of <strong>70% for bachelor's applicants, 75% for master's and PhD applicants, and 90% for health sciences</strong>. Two cautions follow. First, read the percentage on your own transcript or marks sheet — do not convert your CGPA with a formula you found on a forum and then rule yourself in or out on the result; where a conversion is needed, it is the one your university or HEC applies. Second, if your percentage clears the floor, you pass the screen — selection after that is competitive, but the floor itself does not rise because other applicants are stronger. The window runs 10 January to 20 February, so the check takes five minutes and should happen this week."),
   ("h2", "The door that does narrow: Commonwealth Shared"),
   ("p", "Honesty requires naming the exception. Commonwealth Shared Scholarships require, by September 2027, a first degree of at least <strong>upper second class (2:1) standard</strong> — or a second-class degree plus a relevant postgraduate qualification — and the Commission states it cannot substitute work experience for that requirement. A CGPA in the low 3s may or may not equate to that standard depending on your university's grading; what the Wire can say plainly is that this is a published grade standard, checked as eligibility, and a candidate whose degree clearly falls below it should spend their December on the January routes above rather than on a file that fails its first screen. Note also that this cycle's Commonwealth Shared deadline was 8 December 2026 — now closed — which settles the question for most readers this year in any case."),
   ("h2", "Merit competitions and the professor route"),
   ("p", "Two more routes judge the whole record rather than a single number. <strong>Politecnico di Milano's merit scholarships</strong> are decided by an appointed Commission from among admitted students — your admission record, taken together, is the case. And under <strong>CSC Type B</strong>, the single university application is built around a supervisor's acceptance: a professor who has read your research proposal and agreed to supervise you is evidence about your ability that sits alongside the transcript, which is exactly why the Wire's acceptance-letter playbook matters more for a 3.0–3.5 PhD candidate than for anyone else. Research fit, a credible proposal and a named supervisor are the currencies these routes trade in."),
   ("h2", "The working plan for a 3.0–3.5 candidate"),
   ("ul", [
     "<strong>Protect the test score.</strong> On both HEC routes the published floor is 50 out of 100 on HAT or USAT — a score below it ends the file whatever your CGPA is; a valid score at or above it keeps you in.",
     "<strong>Check Türkiye by percentage, not by CGPA folklore</strong> — 70/75/90 by level, from your own marks documents.",
     "<strong>Spend the effort where judgement is holistic:</strong> programme choice, the study plan or research proposal, and — for Type B — the professor email.",
     "<strong>Have documents ready:</strong> HEC attestation takes weeks, not days; a competitive file that cannot produce attested documents on request loses to a ready one.",
   ]),
   ("p", "A CGPA of 3.0–3.5 is a fact about your file, not a verdict on it. The programmes above publish their screens; run yourself against the real ones, in writing, and you will find the season is more open than the group-chat consensus suggests."),
   ("sp", "ScholarPath's listings spell out the requirements route by route for Pakistani students — compare your record against them at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a>, and use this Wire's deadline calendar to sequence the applications."),
  ],
 ),
 dict(
  slug="rejected-last-cycle-five-fixable-reasons",
  title="Rejected last cycle: the 5 fixable reasons",
  category="playbooks",
  date="2026-12-05",
  deadline="",
  deadline_label="",
  excerpt="Most scholarship rejections the Wire sees are not verdicts on ability. They are mechanical failures — one portal of two, a draft left unsubmitted, a reference never uploaded. The five that repeat every cycle, and the fix for each before the January walls.",
  tags=["rejection", "mistakes", "CSC", "HEC", "checklist", "playbook"],
  source_name="HEC — Chinese Government Scholarship Program 2027-28",
  source_url="https://scholarship.hec.gov.pk",
  source_label="scholarship.hec.gov.pk",
  blocks=[
   ("p", "When a strong student is rejected, the story they tell themselves is about merit: the grades were not high enough, the essay was not brilliant enough. Sometimes that is true. But the failures the Wire desk can actually document, cycle after cycle, are mostly mechanical — applications that were never complete in the system's eyes, however good the student behind them was. None of the five below requires you to become a different applicant. All five are fixable in December, before the January deadlines (CSC via HEC on 5 January, Stipendium Hungaricum on 15 January) test them again."),
   ("h2", "1. One portal of two — the application that existed in one country only"),
   ("p", "The single most destructive pattern on this Wire's beat. CSC Type A through HEC lives in <strong>two portals</strong>: HEC's, which builds the nomination pool, and campuschina.org, which holds the scholarship application under Type A with agency number <strong>5861</strong>. Stipendium Hungaricum has the same anatomy: the Tempus system plus the HEC portal as Sending Partner. Every cycle, candidates submit beautifully on one side and never open the other — and each side, seeing nothing, moves on without them. <strong>The fix:</strong> treat the pair as one application. The Wire's two-portal post walks the full mechanics and the ten-minute verification — both portals open, both statuses read, both screenshots saved — and it should be done this week, not in the deadline's shadow."),
   ("h2", "2. The draft that was never submitted"),
   ("p", "HEC states its rule in plain words: it considers only applications marked <strong>Submitted</strong> on its portal; a saved draft is not an application. The same logic runs through every system on this page — a form at 100% that was never finally submitted scores exactly zero, and the applicant often discovers it only when results are announced for a competition they were never in. Portals also punish the opposite habit: Commonwealth Shared applications <strong>cannot be edited after submitting</strong>, so the sequence matters — complete, proofread in the summary, then submit, in that order. <strong>The fix:</strong> submit days early, then log back in and read the status word with your own eyes. 'Submitted' is the only confirmation that counts; a filled form is a hope."),
   ("h2", "3. The test score that was missing, low or out of window"),
   ("p", "Both HEC routes stand on a published floor: a valid <strong>HAT (master's and PhD) or USAT (bachelor's) score of at least 50 out of 100</strong>. Files fail here three ways — no score at all because registration was left until it had closed (for the CSC round, ETC registration closed on 22 November 2026), a score below the floor, or a score outside HEC's published validity window that the applicant assumed would be accepted. <strong>The fix:</strong> in December, the question is verification, not registration — open your HEC profile, confirm the score is recorded, valid and uploaded as a document. If it is not there, the January routes that depend on it are already decided, and your honest move is to build for the next test window and the routes that do not require it, rather than submit a file with a known hole in it."),
   ("h2", "4. Documents that were incomplete — or contradicted each other"),
   ("p", "The Commonwealth Scholarship Commission states that applications without the full supporting documentation by the closing date are <strong>considered ineligible</strong> — and names the traps: transcripts missing pages, and references that never arrived because applicants assumed referees uploaded them (under that scheme, <strong>you</strong> collect and upload the references yourself). The cross-portal version of the same failure is the mismatched pair: a name spelled one way on the HEC file and another on the CSC file, a degree entered on one side and missing on the other, a passport number that does not match. Two files that cannot be confidently joined invite exactly the suspicion you would expect. Add the quiet killer — <strong>attestation started too late</strong>: HEC attestation runs roughly 10 to 15 working days through university verification, and a file that cannot produce attested documents when asked loses to one that can. <strong>The fix:</strong> one master document set, identical everywhere, checked page by page; references chased by you, early; attestation begun four to six weeks before it is needed — which, for January deadlines, means now."),
   ("h2", "5. Aiming at a target that was never open to you"),
   ("p", "The last failure is a reading failure. Commonwealth Shared funds <strong>specific approved courses at participating universities</strong> — a course off the list cannot carry the award, however strong the admission. Politecnico di Milano's merit call admitted only students who had <strong>submitted admission and paid the fee between 1 October and 1 December 2026</strong> — a gate that closed before the scholarship form did. Gates Cambridge has <strong>no single deadline</strong>: your course's funding deadline — 8 December 2026 or 6 January 2027 — is the date, and an earlier course application deadline overrides it. Age screens belong in this family too: CSC's under-25/35/40 and Türkiye's under-21/30/35 limits are applied before merit is ever discussed. <strong>The fix:</strong> before writing anything, read the programme's own eligibility page and write down, in a row, the course list rule, the gates and their dates, and the screens that apply to you. Twenty minutes of reading in December is the cheapest application work there is."),
   ("h2", "The pattern underneath all five"),
   ("p", "Notice what is absent from this list: 'the essay was not good enough' and 'the grades were too low'. Those judgements happen, but they happen to <em>complete</em> applications. The five reasons above strike before judgement begins — they are how complete-looking files quietly remove themselves. Which is good news, of the only kind this desk trades in: every one of them is a process, and a process can be fixed by the same student who failed it last cycle, in the weeks before the next wall."),
   ("sp", "ScholarPath's document checklists and planning tools for Pakistani students are at <a href=\"https://web.scholarpath.workers.dev\" target=\"_blank\" rel=\"noopener\">ScholarPath</a> — run your file against them while the fixes are still cheap."),
  ],
 ),
]

# programme + levels for the deadline calendar (from the verified post data above)
DEADLINE_META = {
 "commonwealth-shared-closing-8-december-2026-who-should-still-apply": ("Commonwealth Shared Scholarships (UK)", ["Master"]),
 "gates-cambridge-december-round-8-december-2026-who-applies": ("Gates Cambridge (UK)", ["Master", "PhD"]),
 "politecnico-di-milano-merit-scholarships-closing-15-december-2026": ("Politecnico di Milano Merit Scholarships (Italy)", ["Master"]),
 "csc-via-hec-closing-5-january-2027-last-week-checklist": ("CSC via HEC — Chinese Government Scholarship (China)", ["Bachelor", "Master", "PhD"]),
 "stipendium-hungaricum-15-january-2027-hec-route-vs-direct-route": ("Stipendium Hungaricum (Hungary)", ["Bachelor", "Master", "PhD"]),
}

POST = {p["slug"]: p for p in POSTS}

# nearest deadlines for the home ticker (sorted by date)
TICKER = sorted([p for p in POSTS if p["deadline"] and p["deadline"] >= _date.today().isoformat()], key=lambda p: p["deadline"])[:3]

# ---------------------------------------------------------------- templates
def esc(s):
    return s.replace("&", "&amp;")

# --- 11 Dec 2026 review: SEO titles (<=60) + description range guard ---
SEO_TITLES_11DEC = {'/': 'Scholarship Deadline Wire — Verified Deadlines', '/posts/cgpa-3-0-to-3-5-fully-funded-routes-still-open/': 'CGPA 3.0–3.5: Fully Funded Routes Still Open', '/posts/commonwealth-shared-closing-8-december-2026-who-should-still-apply/': 'Commonwealth Shared Closed 8 Dec 2026: What Next', '/posts/commonwealth-shared-final-72-hours-checklist/': 'Commonwealth Shared Final Checklist (Closed 8 Dec)', '/posts/csc-via-hec-closing-5-january-2027-last-week-checklist/': 'CSC via HEC Closes 5 Jan 2027: Checklist', '/posts/csc-via-hec-two-portal-trap-both-portals-5-january-2027/': 'CSC via HEC: The Two-Portal Trap Explained', '/posts/fully-funded-scholarships-landing-calendar-2027/': 'Fully Funded Scholarships Calendar 2027', '/posts/gates-cambridge-december-round-8-december-2026-who-applies/': 'Gates Cambridge: 8 Dec or 6 Jan Deadline?', '/posts/hec-attestation-step-by-step-fees-and-timing/': 'HEC Attestation: Steps, Fees and Timing', '/posts/politecnico-di-milano-merit-scholarships-closing-15-december-2026/': 'Politecnico di Milano Scholarships Close 15 Dec', '/posts/professor-acceptance-letter-csc-type-b-email-that-works/': 'CSC Type B Acceptance Letter: Email That Works', '/posts/rejected-last-cycle-five-fixable-reasons/': 'Rejected Last Cycle? 5 Fixable Reasons', '/posts/scholarship-age-limits-by-programme-one-table/': 'Scholarship Age Limits by Programme', '/posts/stipendium-hungaricum-15-january-2027-hec-route-vs-direct-route/': 'Stipendium Hungaricum 15 Jan 2027: HEC Route'}
SEO_DESCS_11DEC = {'/posts/commonwealth-shared-closing-8-december-2026-who-should-still-apply/': 'Commonwealth Shared Scholarships closed at 16:00 GMT on 8 December 2026. What that means now, and the January deadlines worth your file instead.', '/posts/commonwealth-shared-final-72-hours-checklist/': 'Commonwealth Shared closed on 8 December 2026. This final checklist is kept as the record of what had to be inside CSC Central before it shut.', '/posts/gates-cambridge-december-round-8-december-2026-who-applies/': 'Gates Cambridge December-round courses closed 8 December 2026; other courses close 6 January 2027. How to find which date is yours, in full.'}
SEO_PAD_11DEC = ' Checked against official portals, with the checked-on date printed on the page.'
def _seo_fix_11dec(title, desc, path):
    title = SEO_TITLES_11DEC.get(path, title)
    desc = SEO_DESCS_11DEC.get(path, desc)
    desc = desc.strip()
    if desc.endswith("..."):  # pre-truncated excerpt: drop partial last word, pad loop completes it
        desc = desc[:-3].rsplit(" ", 1)[0].rstrip(" ,;:\u2014-") + "."
    desc = desc.replace("...", ".")
    _dangle = {"a","an","the","and","or","to","of","for","with","from","in","on","at","by","is","was","are","were","be","it","its","your","you"}
    while desc.rstrip(".").rsplit(" ",1)[-1].lower() in _dangle or desc.rstrip(".").endswith(("’s","'s")):
        desc = desc.rstrip(".").rsplit(" ",1)[0].rstrip(" ,;:\u2014-") + "."
    if len(desc) > 160:
        cut = desc[:158]
        desc = cut[:cut.rfind(" ")].rstrip(" ,;:") + "."
    desc = desc.rstrip(".") + "."
    for _extra in (SEO_PAD_11DEC, " Checked and dated on the page.",
                   " Sources are linked on the page.", " Updated by the Wire desk.",
                   " Dated and sourced.", " Dated."):
        if len(desc) >= 140:
            break
        if len(desc) + len(_extra) <= 160:  # never truncate a pad mid-sentence
            desc = desc + _extra
    return title, desc

# --- 11 Dec 2026 SEO/query pass: BreadcrumbList schema (matches visible Home crumb) ---
def _crumb_schema(path, title):
    if path == "/":
        return ""
    name = title.split(" | ")[0].split(" \u2014 ")[0].strip()
    if path.startswith("/category/"):
        slug = path.strip("/").split("/")[-1]
        name = {"uae": "UAE"}.get(slug, slug.replace("-", " ").title())
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>\n'

def head(title, desc, path, extra="", noindex=False):
    title, desc = _seo_fix_11dec(title, desc, path)
    if path == "/saved/": noindex = True  # personal list, no search value
    robots = "noindex, follow" if noindex else "index, follow"
    canon = "" if noindex else f'<link rel="canonical" href="{BASE}{path}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-L6PQERF03J"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-L6PQERF03J');
</script>
{canon}
<meta property="og:site_name" content="Scholarship Deadline Wire">
<meta property="og:type" content="{'article' if path.startswith('/posts/') else 'website'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Scholarship Deadline Wire">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=20261220">
{_crumb_schema(path, title) if not noindex else ""}{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><img class="logo-img" src="/logo.svg" alt="Scholarship Deadline Wire logo" width="34" height="34">Scholarship Deadline Wire</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
"""

RELATED_SITES = [
    ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students, checked by a person, with deadlines and eligibility"),
    ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator and closing-merit tables for medical colleges"),
    ("GradeHisab", "https://gradehisab.pages.dev", "GPA and CGPA calculators and grade converters"),
    ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax and salary calculators for 2026-27"),
    ("PaperChain", "https://paperchain.pages.dev", "Apostille & attestation chain builder"),
    ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
]

def related_sites():
    cards = "".join(
        f'<a class="related-card" href="{u}"><span class="related-name">{n}</span>'
        f'<span class="related-desc">{d}</span></a>' for n, u, d in RELATED_SITES)
    return f"""<section class="related-sites wrap">
  <h2>Related sites</h2>
  <div class="related-grid">{cards}</div>
</section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (WebMint hub list, 5 Dec 2026).
# The site itself is excluded from its own directory (matched on BASE).
DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA & CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test & courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA & ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport & age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines & overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity & settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille & attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food & customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse & dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools & converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay & policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker & voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon & animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor & ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert & clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter & text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools & word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age & date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies & anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons & manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders & filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel & name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

def directory_section():
    groups = ""
    for cluster, sites in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> \u2014 {d}</li>'
            for n, u, d in sites if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{cluster}</h3><ul class="dir-list">{items}</ul></div>'
    return f"""<section class="fleet-directory wrap" id="all-our-websites">
  <h2>All our websites</h2>
  <p class="dir-intro">One small fleet of free sites \u2014 study, travel, creator and everyday tools, plus games and legal entertainment. Every site is free to use.</p>
  <div class="dir-grid">{groups}</div>
</section>
"""


CLOSING_BAND = """<section class="closing-band"><div class="wrap">
  <p class="eyebrow on-deep">Scholarship Deadline Wire</p>
  <h2>Scholarship deadlines, verified and dated.</h2>
  <p>Every closing date on this Wire is checked against its official portal before it is printed, and every post carries its checked-on date. Start with the nearest closings, then work the calendar.</p>
  <a class="closing-cta" href="/deadline-calendar/">Open the deadline calendar</a>
  <p class="fine">The Wire covers the programmes it tracks \u2014 not every scholarship on earth. Always confirm on the official portal before you apply.</p>
</div></section>
"""

NATIVE_SLOT = '<div class="ad-slot" data-slot="native"></div>\n'

def footer(slot=True, ads=True):
    # Exactly one Native slot per page (ChatGPT ads plan, 20 Dec 2026).
    # Pages that place the slot near their content pass slot=False;
    # privacy/404 pass ads=False too (ad-free: no slot, no ads.js).
    return (NATIVE_SLOT if slot else '') + related_sites() + CLOSING_BAND + f"""<footer class="site-footer">
  <div class="wrap foot-in">
    <p><strong>Scholarship Deadline Wire</strong> — dated, verified scholarship deadlines and application playbooks for Pakistani and South Asian students, from the Wire desk. An independent publication, not a government or university website. Every post carries its checked-on date and its official source; always confirm on the official portal before you apply.</p>
    <p class="foot-links"><a href="/">Home</a> · <a href="/deadline-calendar/">Deadline Calendar</a> · <a href="/category/deadlines/">Deadlines</a> · <a href="/category/playbooks/">Playbooks</a> · <a href="/category/documents/">Documents</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://web.scholarpath.workers.dev" target="_blank" rel="noopener">ScholarPath</a></p>
    <p class="foot-note">Facts checked on {CHECKED_LONG}. Deadlines and rules change — the official portal named in each post is the final word.</p>
  </div>
</footer>
{('<script src="/assets/js/ads.js?v=20261220" defer></script>\n' if ads else '')}<script src="/assets/js/saved.js?v=20261220" defer></script>
</body>
</html>
"""

def blog_schema():
    data = {"@context": "https://schema.org", "@type": "Blog",
            "name": "Scholarship Deadline Wire", "url": BASE + "/",
            "description": "Dated, verified scholarship deadlines and application playbooks for Pakistani and South Asian students.",
            "publisher": {"@type": "Organization", "name": "Scholarship Deadline Wire", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    data = {"@context": "https://schema.org", "@type": "WebSite",
            "name": "Scholarship Deadline Wire", "url": BASE + "/",
            "description": "Dated, verified scholarship deadlines and application playbooks for Pakistani and South Asian students.",
            "publisher": {"@type": "Organization", "name": "Scholarship Deadline Wire", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def web_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": name,
            "description": desc, "url": BASE + path,
            "isPartOf": {"@type": "WebSite", "name": "Scholarship Deadline Wire", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

UPDATED_11DEC = {
 "commonwealth-shared-closing-8-december-2026-who-should-still-apply":
  "<strong>Update, 11 December 2026: this deadline has closed.</strong> Commonwealth Shared Scholarships shut at 16:00 GMT on 8 December 2026. The post below is kept as published for the record — if you missed it, turn to CSC via HEC (closes 5 January 2027) and Stipendium Hungaricum (15 January 2027) instead.",
 "commonwealth-shared-final-72-hours-checklist":
  "<strong>Update, 11 December 2026: this deadline has closed.</strong> The final 72 hours ended at 16:00 GMT on 8 December 2026. This checklist stays as the record of a correct finish — and as next cycle's preparation list.",
 "gates-cambridge-december-round-8-december-2026-who-applies":
  "<strong>Update, 11 December 2026: the December round has closed.</strong> Courses with an 8 December 2026 funding deadline are shut; courses in the 6 January 2027 round are still open. Check your exact course in the Course Directory today.",
 "fully-funded-scholarships-landing-calendar-2027":
  "<strong>Update, 20 December 2026:</strong> Commonwealth Shared (8 December) and Politecnico di Milano (15 December) have both closed. The next hard walls are CSC via HEC (5 January 2027) and Stipendium Hungaricum (15 January 2027).",
 "politecnico-di-milano-merit-scholarships-closing-15-december-2026":
  "<strong>Update, 20 December 2026: this deadline has closed.</strong> The Politecnico di Milano merit scholarship form shut at 12:00 noon Italian time on 15 December 2026. The post below is kept as published for the record — the January deadlines still open are CSC via HEC (5 January 2027) and Stipendium Hungaricum (15 January 2027).",
 "cgpa-3-0-to-3-5-fully-funded-routes-still-open":
  "<strong>Update, 11 December 2026:</strong> Commonwealth Shared (mentioned below) closed on 8 December 2026. The January routes in this post — CSC via HEC and Stipendium Hungaricum — are still open.",
}

def article_schema(p):
    data = {"@context": "https://schema.org", "@type": "Article", "image": BASE + "/assets/og.png", "inLanguage": "en",
            "headline": p["title"], "description": p["excerpt"],
            "datePublished": p["date"], "dateModified": ("2026-12-20" if p["slug"] in ("politecnico-di-milano-merit-scholarships-closing-15-december-2026","fully-funded-scholarships-landing-calendar-2027") else "2026-12-11" if p["slug"] in UPDATED_11DEC else p["date"]),
            "mainEntityOfPage": BASE + f'/posts/{p["slug"]}/',
            "author": {"@type": "Organization", "name": "The Wire desk — Scholarship Deadline Wire"},
            "publisher": {"@type": "Organization", "name": "Scholarship Deadline Wire", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def save_button(p):
    import html as _html
    return (f'<button class="save-btn" type="button" data-save-slug="{p["slug"]}" '
            f'data-save-title="{_html.escape(p["title"], quote=True)}" '
            f'data-save-url="/posts/{p["slug"]}/" '
            f'data-save-category="{CATEGORIES[p["category"]]}" '
            f'aria-pressed="false">Save</button>')

def post_card(p):
    _verb = "Closed" if p["deadline"] and p["deadline"] < _date.today().isoformat() else "Closes"
    dl = f'<span class="card-deadline" data-deadline="{p["deadline"]}">{_verb} {p["deadline_label"].split("— ")[-1].replace("closes ","")}</span>' if p["deadline"] else ""
    return (f'<div class="post-card">'
            f'<a class="post-card-link" href="/posts/{p["slug"]}/">'
            f'<span class="card-cat">{CATEGORIES[p["category"]]}</span>'
            f'<span class="card-title">{p["title"]}</span>'
            f'<span class="card-excerpt">{p["excerpt"]}</span>{dl}'
            f'<span class="card-go">Read the post →</span></a>'
            f'{save_button(p)}</div>')

def cards_grid(posts, with_ad=False):
    cards = [post_card(p) for p in posts]
    if with_ad and len(cards) > 3:
        cards.insert(3, '<div class="ad-slot in-flow-slot" data-slot="native"></div>')
    return f'<div class="post-grid">{"".join(cards)}</div>'

def blocks_html(p):
    out = []
    for kind, val in p["blocks"]:
        if kind == "h2":
            out.append(f"<h2>{val}</h2>")
        elif kind == "p":
            out.append(f"<p>{val}</p>")
        elif kind == "ul":
            out.append('<ul class="notes">' + "".join(f"<li>{x}</li>" for x in val) + "</ul>")
        elif kind == "table":
            heads, rows = val
            th = "".join(f"<th>{h}</th>" for h in heads)
            trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="tbl-wrap"><table class="data-table"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
        elif kind == "sp":
            out.append(f'<div class="sp-box"><p>{val}</p></div>')
    if len(out) > 2:
        out.insert(2, '<div class="ad-slot" data-slot="native"></div>')
    return "\n  ".join(out)

def source_box(p):
    return (f'<div class="official-box"><p><strong>Official source:</strong> '
            f'<a href="{p["source_url"]}" target="_blank" rel="noopener">{p["source_label"]}</a> — '
            f'{p["source_name"]}. Apply only on the official portal; this site never files applications.</p></div>')

FAQS = [
 ("When does CSC via HEC close for 2027-28?",
  "The HEC portal for the Chinese Government Scholarship Program 2027-28 closes on 5 January 2027 at 4:00 pm Pakistan time. The application is only complete when it is submitted on BOTH portals: the HEC scholarship portal and the CSC portal at campuschina.org, under Program Category Type A with agency number 5861."),
 ("What HAT or USAT score do I need for CSC and Stipendium Hungaricum?",
  "HEC requires a valid HAT score (master's and PhD applicants) or USAT score (bachelor's applicants) of at least 50 out of 100 for both the CSC via HEC call and the Stipendium Hungaricum nomination route."),
 ("When does Stipendium Hungaricum close, and how do Pakistanis apply?",
  "Stipendium Hungaricum closes on 15 January 2027 at 2:00 pm CET (6:00 pm in Pakistan). Pakistani applicants must complete two halves: the Tempus application system and the HEC scholarship portal, because HEC is Pakistan's Sending Partner for the programme."),
 ("When do Commonwealth Shared Scholarships close?",
  "Commonwealth Shared Scholarships for 2027/28 closed at 16:00 GMT on 8 December 2026 — 9:00 pm Pakistan time. The next cycle is the one to prepare for; meanwhile CSC via HEC (5 January 2027) and Stipendium Hungaricum (15 January 2027) are still open."),
 ("How much does HEC attestation cost and how long does it take?",
  "HEC's degree attestation page listed a flat fee of Rs 3,000 per document when checked on 5 December 2026 — a degree and its transcript are two documents. The full cycle takes roughly 10 to 15 working days, so start four to six weeks before the deadline that needs the documents."),
 ("When is the Türkiye Burslari application window?",
  "Türkiye Burslari receives applications through its online system (TBBS) from 10 January to 20 February each year. Its published criteria include age limits (under 21 bachelor's, under 30 master's, under 35 PhD) and minimum academic achievement of 70% for bachelor's and 75% for master's and PhD applicants."),
 ("Does Scholarship Deadline Wire charge anything or file applications?",
  "No. The Wire is a free, independent publication. It never files applications, holds documents or takes payments — every application happens on the official portal named in each post."),
]

def faq_schema():
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def faq_html():
    items = "".join(
        f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in FAQS)
    return (f'<section class="wrap"><h2>Questions students actually ask</h2>'
            f'<div class="faq-list">{items}</div>'
            f'<p class="muted">Answers use only facts already verified on this Wire, checked on {CHECKED_LONG}. '
            f'Full detail — and the official source — is in the linked posts and the '
            f'<a href="/deadline-calendar/">deadline calendar</a>.</p></section>')

def calendar_rows():
    seen, rows = set(), []
    for p in POSTS:
        if not p["deadline"] or p["slug"] not in DEADLINE_META:
            continue
        prog, levels = DEADLINE_META[p["slug"]]
        key = (prog, p["deadline"])
        if key in seen:
            continue
        seen.add(key)
        rows.append((p["deadline"], prog, levels, p))
    return sorted(rows, key=lambda r: r[0])

def page_calendar():
    title = "Deadline Calendar — Scholarship Deadline Wire"
    desc = "Every scholarship deadline the Wire has verified, in one sortable table: filter by month and level, with live countdowns computed from the official closing dates."
    trs = []
    for d, prog, levels, p in calendar_rows():
        month = d[:7]
        trs.append(
            f'<tr data-deadline="{d}" data-month="{month}" data-levels="{",".join(levels)}">'
            f'<td><strong>{prog}</strong></td>'
            f'<td>{", ".join(levels)}</td>'
            f'<td>{p["deadline_label"]}</td>'
            f'<td><span class="count-badge" data-countdown>…</span></td>'
            f'<td><a href="/posts/{p["slug"]}/">Read the post →</a></td></tr>')
    body = f"""{header("/deadline-calendar/")}
<main id="main">
<section class="wrap page-head">
  <h1>Deadline calendar</h1>
  <p class="lede">Every closing date the Wire has verified against its official portal, in one table. Filter by month or by level; the countdown badges are computed in your browser from the closing dates in the posts — no fake timers, and a date only appears here if a full post on this Wire stands behind it. Checked on {CHECKED_LONG}.</p>
</section>
<section class="wrap">
  <div class="cal-controls">
    <label>Month
      <select id="cal-month">
        <option value="">All months</option>
        <option value="2026-12">December 2026</option>
        <option value="2027-01">January 2027</option>
      </select></label>
    <label>Level
      <select id="cal-level">
        <option value="">All levels</option>
        <option value="Bachelor">Bachelor</option>
        <option value="Master">Master</option>
        <option value="PhD">PhD</option>
      </select></label>
  </div>
  <div class="tbl-wrap"><table class="data-table" id="cal-table">
    <thead><tr><th>Programme</th><th>Level</th><th>Closes</th><th>Time left</th><th>Full post</th></tr></thead>
    <tbody>{''.join(trs)}</tbody>
  </table></div>
  <p class="muted" id="cal-empty" hidden>No deadlines match that filter — clear a filter to see the full board.</p>
  <p>Looking further ahead? The <a href="/posts/fully-funded-scholarships-landing-calendar-2027/">2027 landing calendar</a> lays out the whole season month by month, including the windows — like Türkiye Burslari, 10 January to 20 February — that recur each year and are confirmed on the official portal when each round is announced.</p>
</section>
<div class="wrap">{NATIVE_SLOT}</div>
</main>
{footer(slot=False)}
"""
    extra = web_schema(title, desc, "/deadline-calendar/") + '<script src="/assets/js/calendar.js" defer></script>\n'
    return head(title, desc, "/deadline-calendar/", extra) + body

CALENDAR_JS = """/* Scholarship Deadline Wire — deadline calendar: live countdowns + filters.
   Countdowns are computed from the closing dates printed in the posts. */
(function(){
  var rows=Array.prototype.slice.call(document.querySelectorAll('#cal-table tbody tr'));
  if(!rows.length)return;
  function badge(el,d){
    var now=new Date(); now.setHours(0,0,0,0);
    var parts=d.split('-'), end=new Date(+parts[0],+parts[1]-1,+parts[2]);
    var days=Math.round((end-now)/86400000);
    if(days<0){el.textContent='Closed';el.classList.add('is-closed');}
    else if(days===0){el.textContent='Closes today';el.classList.add('is-today');}
    else if(days===1){el.textContent='1 day left';el.classList.add('is-soon');}
    else{el.textContent=days+' days left'; if(days<=14)el.classList.add('is-soon');}
  }
  rows.forEach(function(r){
    var b=r.querySelector('[data-countdown]');
    if(b)badge(b,r.getAttribute('data-deadline'));
  });
  var mSel=document.getElementById('cal-month'),lSel=document.getElementById('cal-level'),
      empty=document.getElementById('cal-empty');
  function apply(){
    var m=mSel?mSel.value:'', l=lSel?lSel.value:'', visible=0;
    rows.forEach(function(r){
      var ok=(!m||r.getAttribute('data-month')===m)&&
             (!l||(','+r.getAttribute('data-levels')+',').indexOf(','+l+',')>-1);
      r.style.display=ok?'':'none'; if(ok)visible++;
    });
    if(empty)empty.hidden=visible>0;
  }
  if(mSel)mSel.addEventListener('change',apply);
  if(lSel)lSel.addEventListener('change',apply);
})();
"""

# ---------------------------------------------------------------- pages
def page_home():
    title = "Scholarship Deadline Wire — Verified Scholarship Deadlines & Playbooks for Pakistani Students"
    desc = "Dated, verified scholarship deadlines and application playbooks for Pakistani and South Asian students — CSC, Commonwealth, Stipendium Hungaricum and more, each checked against its official portal."
    ticker = "".join(
        f'<a class="ticker-item" data-deadline="{p["deadline"]}" href="/posts/{p["slug"]}/"><span class="ticker-date">{p["deadline_label"]}</span></a>'
        for p in TICKER)
    cards = cards_grid(POSTS)
    body = f"""{header("/")}
<main id="main">
<section class="hero">
  <div class="wrap">
    <p class="hero-kicker">From the Wire desk · every date checked against its official portal</p>
    <h1>Scholarship deadlines, <span class="hl">verified and dated.</span></h1>
    <p class="lede">Scholarship Deadline Wire tracks the closing dates that matter to Pakistani and South Asian students — and checks every one against the official portal before printing it. No rumours, no recycled dates from last year's cycle, no fake countdown timers. When a date moves, the move is the news.</p>
    <p class="hero-free">{len(POSTS)} in-depth posts · free to read · no sign-up</p>
    <p class="hero-note">The Wire covers the programmes it tracks — not every scholarship on earth.</p>
  </div>
  <div class="wrap ticker" aria-label="Nearest deadlines">
    <div class="ticker-head"><span>Deadline ticker</span><span>Nearest closings</span></div>
    {ticker}
  </div>
</section>
<div class="wrap">{NATIVE_SLOT}</div>
<section class="wrap search-box">
  <p class="eyebrow">Search</p>
  <h2>Search the Wire</h2>
  <label class="search-label">Find a post
    <input type="search" id="wire-search" placeholder="Try: CSC, Hungary, attestation, professor…" autocomplete="off"></label>
  <div id="search-results" class="post-grid" aria-live="polite"></div>
  <p class="muted">Search runs in your browser over the Wire's post index — titles, excerpts and tags.</p>
</section>
<section class="wrap">
  <p class="eyebrow">Latest posts</p>
  <h2>Latest from the Wire</h2>
  {cards}
</section>
{faq_html()}
<section class="band-tint"><div class="wrap">
  <p class="eyebrow">How it works</p>
  <h2>How the Wire works</h2>
  <div class="steps-grid">
    <div class="step"><span class="step-n">1</span><h3>We watch the portals</h3><p>HEC, the China Scholarship Council, the Commonwealth Scholarship Commission, Tempus and the other official portals — the places dates are actually published.</p></div>
    <div class="step"><span class="step-n">2</span><h3>We print the checked date</h3><p>Every post carries the date it was checked and a box linking the official source. If a detail cannot be verified, it does not go in the post.</p></div>
    <div class="step"><span class="step-n">3</span><h3>You apply officially</h3><p>We never file applications and never charge for anything. The Wire tells you when and what; the application itself happens on the official portal — and ScholarPath's tools help you prepare it.</p></div>
  </div>
</div></section>
<section class="wrap" style="padding:8px 20px 28px"><h2>New guides</h2><p><a href="/open-now/"><strong>Scholarships open now</strong></a> — dated list of verified closings for Pakistani students.</p><p><a href="/turkiye-burslari-2027/"><strong>Türkiye Burslari 2027</strong></a> — 10 January to 20 February window, with an age-and-marks eligibility checker.</p></section>
</main>
{directory_section()}
{footer(slot=False)}
"""
    extra = blog_schema() + website_schema() + faq_schema() + '<script src="/assets/js/search.js" defer></script>\n'
    return head(title, desc, "/", extra) + body

def page_post(p):
    title = f'{p["title"]} | Scholarship Deadline Wire'
    desc = p["excerpt"]
    if len(desc) > 160: desc = desc[:157] + "..."
    _rel = [o for o in POSTS if o["slug"] != p["slug"] and o["category"] == p["category"]]
    if len(_rel) < 3:
        _rel = _rel + [q for q in POSTS if q["slug"] != p["slug"] and q not in _rel][:3 - len(_rel)]
    others = cards_grid(_rel)
    body = f"""{header(f'/category/{p["category"]}/')}
<main id="main">
<article class="wrap article">
  <p class="crumb"><a href="/">Home</a> / <a href="/category/{p['category']}/">{CATEGORIES[p['category']]}</a></p>
  <h1>{p["title"]}</h1>
  <p class="checked-line">Checked on {CHECKED_LONG} · Source: {p["source_name"]}</p>
  {("<aside class=\"source-box\"><p>"+UPDATED_11DEC[p["slug"]]+"</p></aside>") if p["slug"] in UPDATED_11DEC else ""}
  <p class="article-save">{save_button(p)}</p>
  {source_box(p)}
  {blocks_html(p)}
  <p class="tags-line">Filed under: {", ".join(p["tags"])}</p>
</article>
<section class="wrap">
  <h2>More in {CATEGORIES[p['category']]}</h2>
  {others}
</section>
</main>
{footer(slot=False)}
"""
    return head(title, desc, f'/posts/{p["slug"]}/', article_schema(p)) + body


# --- 21 Dec 2026 slot: Turkiye Burslari 2027 guide + eligibility checker (mined Q4) ---
TURKIYE_JS = """document.addEventListener("DOMContentLoaded",function(){
var lvl=document.getElementById('tb-level'),age=document.getElementById('tb-age'),marks=document.getElementById('tb-marks'),out=document.getElementById('tb-out'),copy=document.getElementById('tb-copy');
if(!lvl||!out)return;
var RULES={bachelor:{age:21,marks:70,label:"Bachelor's"},health:{age:21,marks:90,label:"Medicine / dentistry / pharmacy"},masters:{age:30,marks:75,label:"Master's"},phd:{age:35,marks:75,label:"PhD"}};
function run(){
 var r=RULES[lvl.value],a=parseFloat(age.value),m=parseFloat(marks.value);
 if(isNaN(a)||isNaN(m)){out.textContent='Enter your age and marks percentage to see the verdict.';return;}
 var ageOk=a<r.age, marksOk=m>=r.marks, lines=[];
 lines.push(r.label+': age limit under '+r.age+' \u2014 you are '+a+' \u2014 '+(ageOk?'within limit':'OVER the limit')+'.');
 lines.push('Minimum marks '+r.marks+'% \u2014 you have '+m+'% \u2014 '+(marksOk?'meets it':'below it')+'.');
 lines.push(ageOk&&marksOk?'Verdict: you pass both published screens. Prepare documents now; apply on TBBS between 10 January and 20 February 2027 (standing calendar \u2014 confirm in the official 2027 call).':'Verdict: a published screen stops this level. No essay argues with a mechanical screen \u2014 check the January routes still open (CSC via HEC 5 Jan, Stipendium Hungaricum 15 Jan) or another level you qualify for.');
 out.textContent=lines.join(' ');
}
[lvl,age,marks].forEach(function(el){el.addEventListener('input',run);el.addEventListener('change',run);});
if(copy)copy.addEventListener('click',function(){if(navigator.clipboard)navigator.clipboard.writeText(out.textContent);copy.textContent='Copied';});
run();
});"""

def page_turkiye():
    title = "Türkiye Burslari 2027: dates, age limits and marks — eligibility checker"
    desc = "Türkiye Burslari 2027 window 10 January to 20 February (standing calendar): check your age and marks against the published limits for bachelor's, master's, PhD and health sciences."
    faqs = [
      ("When does Türkiye Burslari 2027 open and close?",
       "Türkiye Scholarships runs one application window a year on its TBBS system, 10 January to 20 February on the programme's standing calendar — so the 2027 round is expected 10 January to 20 February 2027. The formal 2027 call had not been published when this page was checked on 21 December 2026; confirm the final dates on turkiyeburslari.gov.tr when the call lands."),
      ("What marks do I need for Türkiye Burslari?",
       "Published minimum academic achievement: 70% for associate and bachelor's applicants, 75% for master's and PhD applicants, and 90% for health sciences (medicine, dentistry and pharmacy)."),
      ("What is the age limit for Türkiye Burslari?",
       "Under 21 for associate and bachelor's programmes, under 30 for master's, and under 35 for PhD programmes, on the programme's published criteria."),
      ("Can Pakistani students apply for Türkiye Burslari?",
       "Yes. Citizens of countries other than Türkiye can apply; Turkish citizens and people who have lost Turkish citizenship cannot. There is no HEC nomination half for this programme — the application is made directly on the TBBS system, unlike CSC via HEC or Stipendium Hungaricum."),
      ("Does the Wire charge or file my Türkiye Burslari application?",
       "No. The Wire publishes verified deadlines and checklists only. Apply yourself, free, on the official TBBS system; anyone charging to file it is selling you a free form."),
    ]
    faq_ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
    faq_items = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q,a in faqs)
    body = f"""{header("/turkiye-burslari-2027/")}
<main id="main">
<section class="wrap article">
  <p class="crumb"><a href="/">Home</a> / <a href="/open-now/">Open now</a></p>
  <h1>Türkiye Burslari 2027: dates, age limits and marks</h1>
  <p class="checked-line">Checked on 21 December 2026 · Source: Türkiye Scholarships (turkiyeburslari.gov.tr) published criteria and standing calendar</p>
  <div class="official-box"><p><strong>Answer in 10 seconds:</strong> the window is <strong>10 January to 20 February 2027</strong> on the programme's standing annual calendar (formal 2027 call not yet published at check date — confirm on the official site). Screens: <strong>under 21 + 70%</strong> bachelor's, <strong>under 30 + 75%</strong> master's, <strong>under 35 + 75%</strong> PhD, <strong>90%</strong> for medicine, dentistry and pharmacy. No HEC half — you apply directly on TBBS.</p></div>
  <h2>Check yourself against the published screens</h2>
  <div class="cal-controls">
    <label>Level
      <select id="tb-level">
        <option value="bachelor">Bachelor's</option>
        <option value="health">Medicine / dentistry / pharmacy</option>
        <option value="masters">Master's</option>
        <option value="phd">PhD</option>
      </select></label>
    <label>Your age (years)
      <input id="tb-age" type="number" min="10" max="80" value="19"></label>
    <label>Your marks (%)
      <input id="tb-marks" type="number" min="0" max="100" value="78"></label>
  </div>
  <p id="tb-out" aria-live="polite"></p>
  <p><button class="save-btn" type="button" id="tb-copy">Copy verdict</button></p>
  <p class="muted">Free · no sign-up · the checker runs on your device and sends nothing anywhere. It tests only the two published screens — programme-specific requirements in the 2027 call are the final word.</p>
  {NATIVE_SLOT}
  <h2>The limits in one table</h2>
  <div class="tbl-wrap"><table class="data-table"><thead><tr><th>Level</th><th>Age limit</th><th>Minimum marks</th><th>Window</th></tr></thead><tbody>
  <tr><td>Associate / bachelor's</td><td>Under 21</td><td>70%</td><td>10 Jan – 20 Feb 2027 (standing calendar)</td></tr>
  <tr><td>Medicine, dentistry, pharmacy</td><td>Under 21</td><td>90%</td><td>10 Jan – 20 Feb 2027 (standing calendar)</td></tr>
  <tr><td>Master's</td><td>Under 30</td><td>75%</td><td>10 Jan – 20 Feb 2027 (standing calendar)</td></tr>
  <tr><td>PhD</td><td>Under 35</td><td>75%</td><td>10 Jan – 20 Feb 2027 (standing calendar)</td></tr>
  </tbody></table></div>
  <h2>What December is for</h2>
  <p>The window is short and the screens are mechanical, so December — not February — is when this application is won or lost. Check your date of birth against the age limit for your level and your percentage against the marks floor today. Then gather transcripts and identity documents once, in one folder, so the January form is data entry rather than archaeology. If a screen stops you, spend January on routes that are still open and genuinely yours: <a href="/posts/csc-via-hec-closing-5-january-2027-last-week-checklist/">CSC via HEC closes 5 January 2027</a> (both portals) and <a href="/posts/stipendium-hungaricum-15-january-2027-hec-route-vs-direct-route/">Stipendium Hungaricum closes 15 January 2027</a> through HEC. The full dated board is on the <a href="/open-now/">open-now page</a>, and the age limits across every programme this Wire tracks are compared in <a href="/posts/scholarship-age-limits-by-programme-one-table/">one table</a>.</p>
  <h2>Honest limits of this page</h2>
  <ul class="notes">
    <li>The 10 January – 20 February window is the programme's <strong>standing annual calendar</strong>; the formal 2027 call, with final dates and stipend rates, had not been published when checked on 21 December 2026. This page will be updated when it lands — until then, treat the window as expected, not announced.</li>
    <li>Passing the age and marks screens is not selection. It only means a human will read your file.</li>
    <li>The Wire never files applications and never charges. Apply free on the official TBBS system.</li>
  </ul>
  <p lang="ur" dir="rtl" style="font-family:'Noto Nastaliq Urdu',serif;line-height:2.2">خلاصہ: ترکیہ برسلاڑی 2027 کی درخواست عام طور پر 10 جنوری سے 20 فروری تک TBBS پر جمع ہوتی ہے۔ بیچلرز کے لیے عمر 21 سال سے کم اور نمبر کم از کم 70 فیصد، ماسٹرز کے لیے عمر 30 سال سے کم اور 75 فیصد، پی ایچ ڈی کے لیے عمر 35 سال سے کم اور 75 فیصد، جبکہ طب، دندان سازی اور فارمیسی کے لیے 90 فیصد درکار ہیں۔ حتمی تاریخیں سرکاری اعلان میں تصدیق کریں۔</p>
  <h2>Questions students actually ask</h2>
  <div class="faq-list">{faq_items}</div>
</section>
</main>
{footer(slot=False)}
"""
    extra = web_schema(title, desc, "/turkiye-burslari-2027/") + f'<script type="application/ld+json">{faq_ld}</script>\n<script>{TURKIYE_JS}</script>\n'
    return head(title, desc, "/turkiye-burslari-2027/", extra) + body

def page_category(slug):
    name = CATEGORIES[slug]
    posts = [p for p in POSTS if p["category"] == slug]
    cards = cards_grid(posts)
    intros = {
        "deadlines": "Confirmed closing dates, each checked against its official portal and printed with its checked-on date. When a date moves, the move is the news.",
        "playbooks": "The working methods behind successful applications — how routes, letters and calendars actually fit together, from the Wire desk.",
        "documents": "Attestation, verification and the paperwork layer every application stands on — steps, fees and honest timing.",
    }
    title = f"{name} — Scholarship Deadline Wire"
    desc = intros[slug]
    if len(desc) > 160: desc = desc[:157] + "..."
    body = f"""{header(f"/category/{slug}/")}
<main id="main">
<section class="wrap page-head">
  <h1>{name}</h1>
  <p class="lede">{intros[slug]}</p>
</section>
<section class="wrap">
  {cards}
  {NATIVE_SLOT}
</section>
</main>
{footer(slot=False)}
"""
    return head(title, desc, f"/category/{slug}/", web_schema(title, desc, f"/category/{slug}/")) + body

def page_saved():
    title = "Saved articles — Scholarship Deadline Wire"
    desc = "Articles you saved on this device, kept in your browser only — no account, no sign-up."
    body = f"""{header("/saved/")}
<main id="main">
<section class="wrap page-head">
  <h1>Saved articles</h1>
  <p class="lede">Articles you save are kept on this device only, in your browser — no account and nothing is sent anywhere. They stay here until you remove them or clear your browser data.</p>
</section>
<section class="wrap">
  <p class="muted" id="saved-empty">You haven't saved anything yet — tap Save on any post.</p>
  <div id="saved-list" class="post-grid"></div>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/saved/", web_schema(title, desc, "/saved/")) + body

def page_about():
    title = "About — Scholarship Deadline Wire"
    desc = "Scholarship Deadline Wire is an independent blog from the Wire desk: dated, verified scholarship deadlines and playbooks for Pakistani and South Asian students."
    body = f"""{header("/about/")}
<main id="main">
<section class="wrap page-head">
  <h1>About the Wire</h1>
</section>
<section class="wrap">
  <p>Scholarship Deadline Wire exists because scholarship information decays. A deadline copied from last year's cycle, a fee from an outdated guide, a route described the way it worked three years ago — each one quietly costs real students real places. The Wire's answer is a newsroom habit applied to scholarships: <strong>every fact is checked against its official source, and the checked-on date is printed on the post</strong>.</p>
  <h2>Who writes it</h2>
  <p>Posts are written and checked by <strong>the Wire desk</strong> — the editorial desk of this publication. We do not invent individual author personas, bylines with borrowed credentials, or 'expert' profiles. The desk's standard is the source box on every post: if you want to know why you should trust a date, follow the link and read the official page yourself.</p>
  <h2>What we are not</h2>
  <ul class="notes">
    <li>Not a government, university or scholarship body — and not affiliated with HEC, the CSC, or any programme named here.</li>
    <li>Not an application service. We never file applications, hold documents or take payments.</li>
    <li>Not a guarantee. A verified deadline is a fact about a portal, not a promise about any individual application.</li>
  </ul>
  <h2>The fleet</h2>
  <p>The Wire is the deadline desk alongside <a href="https://web.scholarpath.workers.dev" target="_blank" rel="noopener">ScholarPath</a>, which carries the listings, eligibility tools and application planners for Pakistani students. The Wire reports <em>when</em> and <em>what changed</em>; ScholarPath helps you do the work.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/about/", web_schema(title, desc, "/about/")) + body

def page_privacy():
    title = "Privacy — Scholarship Deadline Wire"
    desc = "Scholarship Deadline Wire collects no personal data: no accounts, no applications, and the search runs entirely in your browser."
    body = f"""{header("/privacy/")}
<main id="main">
<section class="wrap page-head">
  <h1>Privacy</h1>
</section>
<section class="wrap">
  <h2>The short version</h2>
  <p>Scholarship Deadline Wire has no accounts, no application forms and no comments. The post search runs entirely in your browser — what you type is never stored or sent anywhere. Articles you save with the Save button are stored only in your own browser on this device (localStorage) — they are never sent to us or anyone else, and you can remove them any time from the <a href="/saved/">Saved page</a>.</p>
  <h2>What we do not collect</h2>
  <ul class="notes">
    <li>No names, email addresses, documents or application details — the site never asks for them.</li>
    <li>No sign-ups and no newsletters.</li>
  </ul>
  <h2>Advertising</h2>
  <p>This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
  <h2>Links to official sites</h2>
  <p>When you follow a link to an official portal — HEC, campuschina.org, a programme's own site — that site's privacy policy applies, and its application form will ask for your details, as official forms do. Always check the address bar against the source box in the post you came from.</p>
</section>
</main>
{footer(slot=False, ads=False)}
"""
    return head(title, desc, "/privacy/", web_schema(title, desc, "/privacy/")) + body

def page_404():
    title = "Page not found — Scholarship Deadline Wire"
    desc = "That page does not exist. Start again from the latest deadlines on the Scholarship Deadline Wire home page."
    body = f"""{header("")}
<main id="main">
<section class="wrap page-head">
  <h1>That story has moved</h1>
  <p class="lede">The page you asked for does not exist. Start from the <a href="/">latest posts and the deadline ticker</a>, or browse <a href="/category/deadlines/">Deadlines</a>, <a href="/category/playbooks/">Playbooks</a> and <a href="/category/documents/">Documents</a>.</p>
</section>
</main>
{footer(slot=False, ads=False)}
"""
    return head(title, desc, "/404.html", noindex=True) + body

# ---------------------------------------------------------------- assets
CSS = """/* Scholarship Deadline Wire — hard deep emerald #00693C on pure white. */
:root{--accent:#00693C;--ink:#111;--muted:#555;--line:#e2e2e2;--soft:#E6F2EC}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:var(--ink);background:#fff;line-height:1.65}
.wrap{max-width:1020px;margin:0 auto;padding:0 20px}
a{color:var(--ink);text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:2px}
a:hover{text-decoration-color:var(--ink)}
h1{font-size:2.25rem;line-height:1.15;margin:.2em 0 .4em;font-weight:800;letter-spacing:-.02em}
h2{font-size:1.4rem;margin:1.5em 0 .5em;font-weight:800;letter-spacing:-.01em}
p{margin:.5em 0}
.muted{color:var(--muted);font-size:.92rem}
.lede{font-size:1.12rem;max-width:800px}
.page-head{padding-top:34px}
.crumb{color:var(--muted);font-size:.92rem}
.crumb a{color:var(--muted)}
.site-header{border-bottom:3px solid var(--accent);background:#fff;position:sticky;top:0;z-index:20}
.header-in{display:flex;align-items:center;gap:22px;padding-top:12px;padding-bottom:12px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:9px;font-weight:800;font-size:1.18rem;text-decoration:none}
.logo-img{display:block;width:34px;height:34px;border-radius:8px}
.main-nav{display:flex;gap:4px;flex-wrap:wrap;margin-left:auto}
.main-nav a{text-decoration:none;padding:7px 11px;border-radius:7px;font-weight:600;font-size:.95rem}
.main-nav a:hover{background:var(--soft)}
.main-nav a[aria-current="page"]{background:var(--accent);color:#fff}
.hero{background:var(--ink);color:#fff;padding:50px 0 42px}
.hero h1{color:#fff;font-size:2.6rem}
.hero .hl{background:var(--accent);color:#fff;padding:0 8px;border-radius:4px}
.hero .lede{color:#eee}
.hero-kicker{font-weight:700;letter-spacing:.04em;text-transform:uppercase;font-size:.82rem;color:#9fd8bd}
.ticker{margin-top:26px;border:2px solid var(--accent);border-radius:10px;background:#fff;color:var(--ink);padding:0;overflow:hidden}
.ticker-head{display:flex;justify-content:space-between;background:var(--accent);color:#fff;font-weight:800;font-size:.85rem;letter-spacing:.05em;padding:8px 16px}
.ticker-item{display:block;padding:12px 16px;text-decoration:none;border-top:1px solid var(--line);font-weight:700}
.ticker-item:hover{background:var(--soft)}
.post-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:18px;margin:18px 0 8px}
.post-card{display:flex;flex-direction:column;gap:7px;border:2px solid var(--ink);border-radius:12px;padding:18px;background:#fff}
.post-card:hover{border-color:var(--accent);box-shadow:0 4px 0 var(--accent)}
.post-card-link{display:flex;flex-direction:column;gap:7px;text-decoration:none;flex:1}
.save-btn{align-self:flex-start;margin-top:10px;font:inherit;font-size:.88rem;font-weight:700;padding:7px 14px;border:2px solid var(--accent);border-radius:999px;background:#fff;color:var(--accent);cursor:pointer}
.save-btn:hover{background:var(--soft)}
.save-btn.is-saved{background:var(--accent);color:#fff}
.article-save{margin:10px 0 4px}
.article-save .save-btn{margin-top:0}
.hero-free{font-weight:800;font-size:1.05rem;color:#9fd8bd;margin-top:14px}
.hero-note{color:#ccc;font-size:.95rem}
.post-grid .ad-slot.in-flow-slot{grid-column:1/-1;margin:0 auto}
.card-cat{font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--accent)}
.card-title{font-size:1.12rem;font-weight:800;line-height:1.3}
.card-excerpt{color:#333;font-size:.95rem}
.card-deadline{font-weight:700;font-size:.9rem;color:var(--accent)}
.card-go{margin-top:auto;font-weight:700;color:var(--accent)}
.search-box{margin-top:32px}
.search-label{font-weight:700;display:block;max-width:640px}
.search-label input{display:block;width:100%;margin-top:7px;padding:12px 14px;font:inherit;border:2px solid var(--ink);border-radius:9px;background:#fff}
.steps-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin:16px 0}
.step{border:1px solid var(--line);border-top:5px solid var(--accent);border-radius:10px;padding:16px 18px}
.step-n{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:var(--accent);color:#fff;font-weight:800}
.step h3{margin:.5em 0 .3em}
.article{max-width:760px;padding-top:30px}
.article h2{margin-top:1.4em}
.checked-line{font-weight:700;color:var(--accent);border-left:5px solid var(--accent);padding-left:12px}
.official-box{border:2px solid var(--accent);background:var(--soft);border-radius:10px;padding:14px 18px;margin:18px 0}
.sp-box{border:1px dashed var(--accent);border-radius:10px;padding:12px 18px;margin:20px 0;background:#fff}
ul.notes{padding-left:1.2em}
ul.notes li{margin:.45em 0}
.tags-line{color:var(--muted);font-size:.9rem;margin-top:26px}
.related-sites{margin-top:44px}
.related-sites h2{margin-bottom:.2em}
.related-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin:14px 0 4px}
.related-card{display:flex;flex-direction:column;gap:5px;border:2px solid var(--ink);border-radius:12px;padding:15px 17px;text-decoration:none;background:#fff}
.related-card:hover{border-color:var(--accent);box-shadow:0 4px 0 var(--accent)}
.related-name{font-weight:800;font-size:1.05rem;color:var(--accent)}
.related-desc{color:#333;font-size:.92rem}
.fleet-directory{margin-top:44px}
.dir-intro{color:var(--muted,#555);font-size:.92rem}
.dir-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:4px 24px}
.dir-group h3{font-size:.95rem;color:var(--accent);margin:14px 0 4px}
.dir-list{list-style:none;margin:0;padding:0}
.dir-list li{font-size:.9rem;margin:.32em 0;color:var(--muted,#555)}
.dir-list a{font-weight:700;color:var(--accent);text-decoration:none}
.dir-list a:hover{text-decoration:underline}
.site-footer{border-top:3px solid var(--accent);margin-top:52px;padding:26px 0 34px;background:#fff}
.foot-links a{font-weight:600}
.foot-note{color:var(--muted);font-size:.9rem}
.tbl-wrap{overflow-x:auto;margin:16px 0}
.data-table{border-collapse:collapse;width:100%;min-width:560px}
.data-table th{background:var(--accent);color:#fff;text-align:left;padding:10px 12px;font-size:.92rem}
.data-table td{border:1px solid var(--line);padding:10px 12px;vertical-align:top}
.data-table tbody tr:nth-child(even){background:var(--soft)}
.count-badge{display:inline-block;font-weight:800;font-size:.85rem;border:2px solid var(--accent);color:var(--accent);border-radius:999px;padding:2px 10px;white-space:nowrap}
.count-badge.is-soon{background:var(--accent);color:#fff}
.count-badge.is-today{background:var(--ink);border-color:var(--ink);color:#fff}
.count-badge.is-closed{border-color:var(--muted);color:var(--muted)}
.cal-controls{display:flex;gap:16px;flex-wrap:wrap;margin:14px 0 4px}
.cal-controls label{font-weight:700}
.cal-controls select{display:block;margin-top:5px;padding:9px 11px;font:inherit;border:2px solid var(--ink);border-radius:8px;background:#fff}
.faq-list{display:grid;gap:14px;margin:16px 0}
.faq-item{border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:8px;padding:12px 16px}
.faq-item h3{margin:.2em 0 .3em;font-size:1.05rem}
.faq-item p{margin:.2em 0}
@media (max-width:640px){.hero h1{font-size:2rem}h1{font-size:1.8rem}.main-nav{margin-left:0}}

.ad-slot{margin:22px auto;text-align:center}
.ad-label{display:none;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#666;text-align:center;margin-bottom:6px}
.ad-slot.filled .ad-label{display:block}
@media (max-width:760px){.ad-slot.leader-slot{display:none}}

/* === Design Elevation (kit) — #00693C as field; identity hex unchanged === */
:root{--brand:#00693C;--brand-deep:#003D24;--brand-ink:#00512E;--tint-1:color-mix(in srgb,var(--brand) 7%,#fff);--tint-2:color-mix(in srgb,var(--brand) 14%,#fff);--line:color-mix(in srgb,var(--brand) 18%,#fff);--sh-1:0 1px 2px rgba(0,61,36,.06),0 10px 30px -12px rgba(0,61,36,.18);--sh-2:0 2px 4px rgba(0,61,36,.08),0 24px 48px -16px rgba(0,61,36,.28);--r-s:10px;--r-m:14px;--r-l:20px;--r-pill:999px;--s1:8px;--s2:16px;--s3:24px;--s4:32px;--s5:48px;--s6:64px}
body{font-family:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;font-size:16.5px}
.wrap{max-width:1180px;padding:0 24px}
h1{font-size:clamp(2rem,4vw,2.6rem);letter-spacing:-.025em;line-height:1.08}
h2{font-size:clamp(1.7rem,3.2vw,2.4rem);letter-spacing:-.02em;line-height:1.15}
.lede{font-size:1.2rem;line-height:1.55}
.eyebrow{font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.14em;color:var(--brand-ink);margin:0 0 10px}
.eyebrow.on-deep{color:#9fd8bd}
section.wrap,section.search-box{padding-top:clamp(40px,6vw,64px);padding-bottom:8px}
.band-tint{background:var(--tint-1);padding:clamp(56px,9vw,88px) 0;margin-top:clamp(40px,6vw,64px)}
.band-tint .wrap{padding-top:0;padding-bottom:0}
.hero{background:linear-gradient(168deg,#00512E,var(--brand-deep) 62%,#002A18);padding:clamp(56px,8vw,88px) 0 0}
.hero h1{font-size:clamp(2.5rem,5.2vw,3.9rem);line-height:1.05}
.hero-kicker{font-size:12px;letter-spacing:.14em;color:#9fd8bd}
.ticker{border:none;border-radius:var(--r-l);box-shadow:var(--sh-2);margin-bottom:-34px;position:relative;z-index:2}
.post-card{border:1px solid var(--line);border-radius:var(--r-m);padding:24px;box-shadow:var(--sh-1)}
.post-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.related-card{border:1px solid var(--line);border-radius:var(--r-m);padding:20px;box-shadow:var(--sh-1)}
.related-card:hover{border-color:var(--brand);box-shadow:var(--sh-2)}
.step{border:1px solid var(--line);border-top:none;border-radius:var(--r-m);padding:24px;background:#fff;box-shadow:var(--sh-1)}
.faq-item{border:1px solid var(--line);border-left:none;border-radius:var(--r-m);padding:18px 22px;background:#fff;box-shadow:var(--sh-1)}
.save-btn{border-radius:var(--r-pill);padding:9px 18px;transition:all .18s}
.save-btn:hover{transform:translateY(-1px)}
.page-head{padding-top:0}
.page-head-band{background:var(--tint-1);padding:clamp(36px,5vw,52px) 0 8px;margin-bottom:8px}
.closing-band{background:linear-gradient(168deg,#00512E,var(--brand-deep) 65%,#002A18);color:#fff;padding:clamp(56px,9vw,88px) 0;margin-top:56px}
.closing-band h2{color:#fff;margin:.1em 0 .35em}
.closing-band p{color:#D9EFE3;max-width:760px}
.closing-band .fine{color:#9fd8bd;font-size:.9rem}
.closing-cta{display:inline-block;background:#fff;color:var(--brand-deep);font-weight:700;text-decoration:none;padding:13px 26px;border-radius:var(--r-pill);box-shadow:var(--sh-1);margin-top:10px}
.closing-cta:hover{transform:translateY(-1px)}
.site-footer{border-top:none;margin-top:0}

/* === Pass 2 refinement (8 Dec) — focus/selection/motion, anchor offset, card motion === */
::selection{background:var(--tint-2);color:var(--brand-ink)}
:focus-visible{outline:3px solid var(--brand-ink);outline-offset:2px;border-radius:4px}
.hero :focus-visible,.closing-band :focus-visible{outline-color:#fff}
html{scroll-padding-top:84px}
h1,h2{text-wrap:balance}
.post-card,.related-card{transition:box-shadow .18s ease,border-color .18s ease,transform .18s ease}
.post-card:hover,.related-card:hover{transform:translateY(-1px)}
.count-badge,.card-deadline,.data-table,.ticker-head{font-variant-numeric:tabular-nums}
.article{padding-top:var(--s4)}
@media (max-width:640px){html{scroll-padding-top:132px}.data-table th,.data-table td{padding:8px 10px;font-size:.9rem}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{transition:none!important;animation:none!important;scroll-behavior:auto!important}.post-card:hover,.related-card:hover,.save-btn:hover,.closing-cta:hover{transform:none}}

/* === Rebuild 16 Dec batch7a — subject-first, white canvas, hard colour #00693C, 'Libre Franklin' === */
:root{--rb-brand:#00693C;--rb-deep:#003D24;--rb-ink:#14201A;--rb-soft:#E6F2EC}
body{font-family:'Libre Franklin',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#fff;color:var(--rb-ink)}
h1,h2,h3,.logo{font-family:'Libre Franklin',system-ui,sans-serif;letter-spacing:-.015em}
.site-header{background:#fff;color:var(--rb-ink);border-bottom:3px solid var(--rb-brand);box-shadow:none}
.site-header .logo{color:var(--rb-ink)}
.main-nav a{color:var(--rb-ink);font-weight:600;border-radius:8px}
.main-nav a:hover{background:var(--rb-soft)}
.main-nav a[aria-current="page"]{background:var(--rb-brand);color:#fff;text-decoration:none}
.hero,.hero-band{background-color:#fff;background-image:linear-gradient(#00693C14 1px,transparent 1px),linear-gradient(90deg,#00693C14 1px,transparent 1px);background-size:56px 56px;color:var(--rb-ink);padding:clamp(26px,4.5vw,48px) 0 clamp(22px,4vw,40px);border-bottom:3px solid var(--rb-brand)}
.hero-band{padding-left:max(24px,calc(50vw - 566px));padding-right:max(24px,calc(50vw - 566px))}
.hero h1,.hero-band h1{color:var(--rb-ink);font-size:clamp(2.05rem,4.6vw,3.35rem);line-height:1.07;font-weight:800;max-width:19em;margin:.15em 0 .35em}
.hero h1 .hl,.hero-band h1 .hl,.hero-band h1 .h1-accent{color:var(--rb-brand);background:none;padding:0}
.hero .lede,.hero-band .lede,.hero p.lede{color:#3d4652;font-size:1.13rem;line-height:1.55;max-width:46em}
.hero-kicker,.kicker,.eyebrow,.eyebrow.on-deep,.eyebrow-on-deep{text-transform:none;letter-spacing:0;font-size:.98rem;font-weight:700;color:var(--rb-brand);margin:0 0 8px}
.hero-kicker::before,.kicker::before,.eyebrow::before{content:"";display:inline-block;width:11px;height:11px;background:var(--rb-brand);margin-right:9px;border-radius:2px}
.hero-free,.hero-band .hero-free,.hero p.free-line,.free-line{color:var(--rb-brand);font-weight:700}
.hero-note{color:#5a6470}
.band,.band-section{padding:clamp(34px,5vw,56px) 0}
.band-tint{background:var(--rb-soft);padding:clamp(34px,5vw,56px) 0;margin-top:clamp(28px,4vw,44px)}
.post-card,.related-card,.sister-card,.card{border:2px solid var(--rb-ink);border-radius:10px;box-shadow:4px 4px 0 var(--rb-soft);background:#fff;transition:transform .16s ease,box-shadow .16s ease}
.post-card:hover,.related-card:hover,.sister-card:hover,.card:hover{border-color:var(--rb-ink);transform:translate(-1px,-1px);box-shadow:6px 6px 0 var(--rb-brand)}
.step,.faq-item{border:2px solid var(--rb-ink);border-radius:10px;box-shadow:4px 4px 0 var(--rb-soft);background:#fff}
.closing-band{background:var(--rb-deep);background-image:none;color:#fff;padding:clamp(38px,6vw,60px) 0;margin-top:44px}
.closing-cta,.btn,.btn-primary{border-radius:8px;font-weight:700}
.closing-cta{background:#fff;color:var(--rb-deep);box-shadow:4px 4px 0 rgba(0,0,0,.35)}
.save-btn{border:2px solid var(--rb-brand);color:var(--rb-brand);border-radius:8px;background:#fff}
.save-btn.is-saved{background:var(--rb-brand);color:#fff}
input,select,textarea{font:inherit}
input:focus,select:focus,textarea:focus{outline:3px solid var(--rb-soft);border-color:var(--rb-brand)}
.site-footer{border-top:3px solid var(--rb-brand);background:#fff}
.ad-slot{margin:26px auto;text-align:center;max-width:1100px}
.ad-label{display:none;font-size:11px;color:#666;text-align:center;margin-bottom:6px}
.ad-slot.filled .ad-label{display:block}
@media (max-width:760px){.ad-slot.leader-slot{display:none}}
@media (max-width:700px){
  .header-in{flex-wrap:nowrap;gap:10px;padding-top:10px;padding-bottom:10px}
  .logo{font-size:1.02rem;white-space:nowrap}
  .main-nav{flex-wrap:nowrap;overflow-x:auto;margin-left:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch}
  .main-nav::-webkit-scrollbar{display:none}
  .main-nav a{white-space:nowrap;padding:7px 9px;font-size:.92rem}
  .hero h1,.hero-band h1{font-size:2rem}
}
@keyframes rb-rise{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.hero .wrap>*,.hero-band>*{animation:rb-rise .55s ease both}
.hero .wrap>*:nth-child(2),.hero-band>*:nth-child(2){animation-delay:.07s}
.hero .wrap>*:nth-child(3),.hero-band>*:nth-child(3){animation-delay:.14s}
.hero .wrap>*:nth-child(4),.hero-band>*:nth-child(4){animation-delay:.21s}
@media (prefers-reduced-motion:reduce){.hero .wrap>*,.hero-band>*{animation:none}.post-card:hover,.related-card:hover{transform:none}}

.ticker{border:2px solid var(--rb-ink);border-radius:10px;box-shadow:6px 6px 0 var(--rb-soft);margin-top:22px}
.ticker-head{background:var(--rb-brand);letter-spacing:0;text-transform:none;font-size:.95rem;padding:10px 16px}
.ticker-item{font-variant-numeric:tabular-nums}
.card-deadline{display:inline-block;background:var(--rb-soft);border:1.5px solid var(--rb-brand);border-radius:6px;padding:2px 8px;width:fit-content}
.card-cat{text-transform:none;letter-spacing:0;font-size:.88rem}
.search-label input{border:2px solid var(--rb-ink);border-radius:8px}


/* batch7a polish: on-white contrast for former on-deep text */
.hero .kicker,.hero-band .kicker,.hero .hero-kicker{color:var(--rb-brand)}
.hero-band .free-line,.hero-band .hero-free,.free-line strong{color:var(--rb-ink)}
.hero-band .hero-free strong{color:var(--rb-brand)}
.stat .lab,.proof-note,.hero-band .proof-note{color:#4a4238}
@media (max-width:700px){.header-in{flex-direction:row;align-items:center}}

"""

SEARCH_JS = """/* Scholarship Deadline Wire — client-side post search over the generated index. */
(function(){
  var input=document.getElementById('wire-search'),box=document.getElementById('search-results');
  if(!input||!box)return;
  var posts=[];
  fetch('/assets/js/search-index.json').then(function(r){return r.json();}).then(function(d){posts=d;}).catch(function(){});
  function card(p){
    var t=p.title.replace(/&/g,'&amp;').replace(/"/g,'&quot;');
    return '<div class="post-card"><a class="post-card-link" href="/posts/'+p.slug+'/">'+
      '<span class="card-cat">'+p.category+'</span>'+
      '<span class="card-title">'+p.title+'</span>'+
      '<span class="card-excerpt">'+p.excerpt+'</span>'+
      '<span class="card-go">Read the post \\u2192</span></a>'+
      '<button class="save-btn" type="button" data-save-slug="'+p.slug+'" data-save-title="'+t+'" data-save-url="/posts/'+p.slug+'/" data-save-category="'+p.category+'" aria-pressed="false">Save</button></div>';
  }
  input.addEventListener('input',function(){
    var q=input.value.trim().toLowerCase();
    if(!q){box.innerHTML='';return;}
    var hits=posts.filter(function(p){
      return (p.title+' '+p.excerpt+' '+p.tags.join(' ')).toLowerCase().indexOf(q)>-1;
    });
    box.innerHTML=hits.length?hits.map(card).join(''):'<p class="muted">No posts match \\u2014 try a programme name like CSC or Hungary.</p>';
  });
})();
"""

FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           '<rect width="64" height="64" rx="14" fill="#00693C"/>'
           '<rect x="13" y="16" width="38" height="37" rx="5" fill="#fff"/>'
           '<path d="M13 21a5 5 0 0 1 5-5h28a5 5 0 0 1 5 5v6H13z" fill="#00693C"/>'
           '<rect x="21" y="10" width="5" height="12" rx="2.5" fill="#fff"/>'
           '<rect x="38" y="10" width="5" height="12" rx="2.5" fill="#fff"/>'
           '<circle cx="32" cy="40" r="10" fill="#00693C"/>'
           '<path d="M32 33.5V40l4.5 2.7" stroke="#fff" stroke-width="3" fill="none" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>')

MANIFEST = json.dumps({
    "name": "Scholarship Deadline Wire",
    "short_name": "Deadline Wire",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#ffffff",
    "theme_color": ACCENT,
    "icons": [
        {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
    ],
}, indent=1)

CSS += """
/* Rounded human type (18 Dec 2026): Nunito ExtraBold headings and logo,
   plain Source Sans 3 body, sentence-case eyebrows, no coloured headline word. */
body{font-family:"Source Sans 3","Noto Nastaliq Urdu",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
h1,h2,h3,h4,.logo,.brand,.foot-brand{font-family:"Nunito","Source Sans 3",system-ui,sans-serif;font-weight:800;letter-spacing:-.01em;line-height:1.12}
.eyebrow,.kicker,.hero-kicker,.show-eyebrow{font-family:"Nunito","Source Sans 3",sans-serif;font-weight:700;letter-spacing:0;text-transform:none;font-style:normal}
h1>span,h2>span,h1 em,h1 .hl,h2 .hl,h1 .mint-word,.logo-accent{color:inherit!important;background:none!important;-webkit-text-fill-color:currentColor!important;font-style:normal}
.btn,button{letter-spacing:0}
.skip-link{position:absolute;left:-9999px;top:0;background:#fff;color:#111;padding:10px 16px;z-index:50;font-weight:700}
.skip-link:focus{left:8px;top:8px}
.ad-slot:empty{margin:0}
"""

# ---------------------------------------------------------------- main
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    emit("deadline-calendar/index.html", page_calendar(), "/deadline-calendar/")
    for p in POSTS:
        emit(f'posts/{p["slug"]}/index.html', page_post(p), f'/posts/{p["slug"]}/')
    for slug in CATEGORIES:
        emit(f"category/{slug}/index.html", page_category(slug), f"/category/{slug}/")
    emit("turkiye-burslari-2027/index.html", page_turkiye(), "/turkiye-burslari-2027/")
    emit("saved/index.html", page_saved(), "/saved/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    write("assets/css/style.css", CSS)
    write("assets/js/search.js", SEARCH_JS)
    write("assets/js/calendar.js", CALENDAR_JS)
    index = [{"slug": p["slug"], "title": p["title"], "excerpt": p["excerpt"],
              "tags": p["tags"], "category": CATEGORIES[p["category"]]} for p in POSTS]
    write("assets/js/search-index.json", json.dumps(index, indent=1))
    write("favicon.svg", FAVICON)
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-21</lastmod></url>\n' for u in urls if u != "/saved/")
    items += f'  <url><loc>{BASE}/open-now/</loc><lastmod>2026-12-21</lastmod></url>\n'
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write(INDEXNOW_KEY + ".txt", INDEXNOW_KEY)
    print(f"Built {len(urls)} pages + 404, {len(POSTS)} posts")

if __name__ == "__main__":
    main()
