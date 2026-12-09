import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "website")
cfg = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))

def fill(s):
    m = {
        "NAME": cfg["product_name"], "TAGLINE": cfg["tagline"], "BUSINESS": cfg["business_name"],
        "EMAIL": cfg["email"], "ADDRESS": cfg["address"], "PRICE": cfg["price_inr"],
        "FREE": cfg["free_requests"], "REFUND_DAYS": cfg["refund_days"], "PAYMENT": cfg["payment_processor"],
        "CITY": cfg["governing_city"], "GRIEVANCE": cfg["grievance_name"], "DATE": cfg["effective_date"],
    }
    for k, v in m.items():
        s = s.replace("[[%s]]" % k, v)
    return s

NAV = [("index.html", "Home"), ("pricing.html", "Pricing"), ("contact.html", "Contact")]
FOOT = [("terms.html", "Terms & Conditions"), ("privacy.html", "Privacy Policy"),
        ("refund.html", "Refund & Cancellation"), ("contact.html", "Contact")]

def page(fname, title, body, desc):
    nav = "".join('<a href="%s"%s>%s</a>' % (h, ' class="active"' if h == fname else "", t) for h, t in NAV)
    foot = "".join('<a href="%s">%s</a>' % (h, t) for h, t in FOOT)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | [[NAME]]</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%E2%9C%A6%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><div class="wrap"><a class="logo" href="index.html">&#10022; [[NAME]]</a><nav>{nav}</nav></div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<p>{foot}</p>
<p>&copy; 2026 [[BUSINESS]]. All rights reserved. [[NAME]] is an independent product and is not affiliated with or endorsed by Anthropic, OpenAI or Google. Product and company names are trademarks of their respective owners.</p>
</div></footer>
</body>
</html>"""
    return fill(html)

store = cfg["store_url"].strip()
cta = ('<a class="btn" href="%s">Add to Chrome</a>' % store) if store else \
      '<a class="btn" href="contact.html">Get early access</a>'

pages = {}

pages["index.html"] = ("Explain any text instantly", "[[TAGLINE]]", f"""
<section class="hero">
<h1>Understand anything you read, in one click</h1>
<p>[[TAGLINE]] Highlight a word, phrase, abbreviation or sentence and [[NAME]] explains it using the text around it, without leaving the page.</p>
{cta} <a class="btn ghost" href="pricing.html">See pricing</a>
</section>
<div class="grid">
<div class="card"><h3>Explains in context</h3><p>It reads the paragraph around your selection, so the explanation fits what you are actually reading.</p></div>
<div class="card"><h3>Works on any website</h3><p>Articles, documentation, research papers, code pages and more. Highlight, click the icon, done.</p></div>
<div class="card"><h3>Ask follow-up questions</h3><p>Not clear yet? Ask a follow-up in the same panel and keep reading.</p></div>
<div class="card"><h3>Your choice of AI</h3><p>Use your own Claude, ChatGPT or Gemini API key, or use our hosted plan with no setup.</p></div>
<div class="card"><h3>Only when you ask</h3><p>Nothing is sent until you request an explanation. We do not track your browsing history.</p></div>
<div class="card"><h3>Keyboard shortcut</h3><p>Press Ctrl+Shift+E (Cmd+Shift+E on Mac) or use the right-click menu.</p></div>
</div>
<h2>How it works</h2>
<ol>
<li>Install the [[NAME]] browser extension.</li>
<li>Highlight any text on a web page.</li>
<li>Click the small icon that appears, or press the shortcut.</li>
<li>Read the explanation and ask follow-ups if you want.</li>
</ol>
<p class="note">Start free with [[FREE]] explanations per month. Upgrade to Pro for &#8377;[[PRICE]] per month when you need more.</p>
""")

pages["pricing.html"] = ("Pricing", "Simple pricing for [[NAME]]: a free plan and a Pro plan.", """
<h1>Pricing</h1>
<p>All prices are in Indian Rupees (INR). Payments are processed securely by [[PAYMENT]].</p>
<div class="grid">
<div class="card"><h3>Free</h3><div class="price">&#8377;0</div>
<ul><li>[[FREE]] explanations per month</li><li>Works on any website</li><li>Follow-up questions</li><li>Use your own API key for unlimited use</li></ul></div>
<div class="card"><h3>Pro</h3><div class="price">&#8377;[[PRICE]] <small>/ month</small></div>
<ul><li>Much higher usage limit</li><li>No API key needed</li><li>Follow-up questions</li><li>Email support</li></ul>
<p><a class="btn" href="contact.html">Get Pro</a></p></div>
</div>
<h2>Good to know</h2>
<ul>
<li>The free plan renews every month. Unused free explanations do not carry over.</li>
<li>Pro is prepaid for each billing period. You can cancel any time, see our <a href="refund.html">Refund &amp; Cancellation Policy</a>.</li>
<li>Prefer to pay the AI provider directly? Add your own Claude, ChatGPT or Gemini API key in the extension settings and use it without our usage limits. You pay the provider for the usage.</li>
<li>Applicable taxes, if any, are shown before you pay.</li>
</ul>
""")

pages["contact.html"] = ("Contact", "Contact and support for [[NAME]].", """
<h1>Contact us</h1>
<p>Questions, support requests, payment issues or feedback? We read every message and reply within 2 business days.</p>
<div class="card">
<p><strong>Email:</strong> <a href="mailto:[[EMAIL]]">[[EMAIL]]</a></p>
<p><strong>Business name:</strong> [[BUSINESS]]</p>
<p><strong>Registered address:</strong> [[ADDRESS]]</p>
</div>
<h2>For payment issues</h2>
<p>Please include your registered email address, the amount, the date and the transaction reference (UTR or order ID) so we can resolve it quickly.</p>
<h2>Grievance contact</h2>
<p>Grievance Officer: [[GRIEVANCE]], <a href="mailto:[[EMAIL]]">[[EMAIL]]</a>. We acknowledge complaints within 48 hours and aim to resolve them within 30 days.</p>
""")

pages["terms.html"] = ("Terms & Conditions", "Terms and conditions for using [[NAME]].", """
<h1>Terms &amp; Conditions</h1>
<p>Effective date: [[DATE]]</p>
<p>These terms apply to your use of the [[NAME]] browser extension and this website (together, the "Service"), provided by [[BUSINESS]] ("we", "us"). By installing or using the Service you agree to these terms.</p>

<h2>1. The Service</h2>
<p>[[NAME]] lets you select text on a web page and receive an AI-generated explanation. Explanations are produced by third-party AI models (such as those from Anthropic, OpenAI or Google) either through your own API key or through our hosted plans.</p>

<h2>2. Plans and usage limits</h2>
<p>The free plan includes [[FREE]] explanations per month. The Pro plan costs &#8377;[[PRICE]] per billing period and has a higher usage limit. We may change plans, limits and prices with reasonable notice on this website; changes do not affect a period you have already paid for.</p>

<h2>3. Accounts</h2>
<p>Paid plans require an account identified by your email address. You are responsible for activity under your account and for keeping any API keys you enter private. Do not share your account in a way that bypasses usage limits.</p>

<h2>4. Payments</h2>
<p>Payments are made in INR through [[PAYMENT]] using UPI or other methods it offers. We do not receive or store your UPI PIN, card details or bank login. Your plan is activated after the payment is confirmed. See our <a href="refund.html">Refund &amp; Cancellation Policy</a>.</p>

<h2>5. Acceptable use</h2>
<p>You agree not to: use the Service for unlawful purposes; attempt to disrupt, reverse engineer or overload it; abuse free limits with automated or fake accounts; or submit content you have no right to submit. We may suspend access for misuse.</p>

<h2>6. AI output</h2>
<p>AI explanations can be incomplete or wrong. They are for general information only and are not legal, medical, financial or other professional advice. Check important information with reliable sources.</p>

<h2>7. Your content</h2>
<p>You keep all rights to the text you select and to the explanations you receive. You allow us to process that text only to provide the Service, as described in our <a href="privacy.html">Privacy Policy</a>.</p>

<h2>8. Third-party services</h2>
<p>The Service depends on third-party AI providers, browsers and payment processors. We are not responsible for their availability or policies. When you use your own API key, your use is also subject to that provider's terms and charges.</p>

<h2>9. Availability and changes</h2>
<p>We aim for a reliable Service but do not guarantee uninterrupted availability. We may update, suspend or discontinue features, and we may update these terms by posting the new version here.</p>

<h2>10. Termination</h2>
<p>You can stop using the Service at any time by uninstalling the extension and cancelling any plan. We may terminate accounts that breach these terms.</p>

<h2>11. Limitation of liability</h2>
<p>To the fullest extent permitted by law, the Service is provided "as is", and we are not liable for indirect or consequential losses. Our total liability for any claim is limited to the amount you paid us in the three months before the claim.</p>

<h2>12. Governing law</h2>
<p>These terms are governed by the laws of India. Courts in [[CITY]] have jurisdiction, subject to any rights you have under applicable consumer law.</p>

<h2>13. Contact</h2>
<p>Questions about these terms: <a href="mailto:[[EMAIL]]">[[EMAIL]]</a>.</p>
""")

pages["privacy.html"] = ("Privacy Policy", "How [[NAME]] collects, uses and protects your data.", """
<h1>Privacy Policy</h1>
<p>Effective date: [[DATE]]</p>
<p>[[BUSINESS]] ("we", "us") provides the [[NAME]] browser extension and this website. This policy explains what data we handle and why.</p>

<h2>1. What the extension reads</h2>
<p>When you highlight text and ask for an explanation, the extension reads: the text you highlighted, the surrounding text of that section of the page (up to about 1,500 characters) and the page title. This is used only to generate your explanation. The extension does nothing until you request an explanation. We do not collect your browsing history and do not read pages in the background.</p>

<h2>2. Two ways to use the extension</h2>
<p><strong>Your own API key.</strong> You enter a key from Anthropic, OpenAI or Google in the extension settings. The key is stored only in your browser's local extension storage on your device. Your highlighted text goes directly from your browser to the provider you selected; it does not pass through our servers. The provider's own privacy policy and charges apply.</p>
<p><strong>Hosted plans (Free and Pro).</strong> The text described above is sent to our server, which forwards it to an AI provider and returns the explanation. We use the content only to provide your explanation and do not keep the highlighted text or the explanation after the request is complete. We keep limited technical logs (for example, timestamps, request counts and error codes) to enforce usage limits and fix problems.</p>

<h2>3. Account and payment data</h2>
<p>For hosted plans we collect your email address, plan status and usage counts. For paid plans we also keep payment records such as order ID, transaction reference, amount, date and status. Payments are handled by [[PAYMENT]]; we never receive or store your UPI PIN, card number or bank login.</p>

<h2>4. Browser permissions</h2>
<ul>
<li><strong>Content script on web pages:</strong> to detect your text selection and show the explanation panel.</li>
<li><strong>Storage:</strong> to save your settings, provider choice and API key on your device.</li>
<li><strong>Context menu:</strong> to add the right-click "Explain" option.</li>
<li><strong>Access to AI provider and our server domains:</strong> to send the explanation request you start.</li>
</ul>

<h2>5. Who we share data with</h2>
<p>We share data only with service providers needed to run the Service: the AI provider that generates your explanation, the payment processor, and our hosting and email providers. We do not sell your data, and we do not use it for advertising, credit or lending decisions. We may disclose data if required by law.</p>

<h2>6. Chrome Web Store limited use</h2>
<p>The use of information received from Google APIs and the browser will adhere to the Chrome Web Store User Data Policy, including the Limited Use requirements. Data is used only to provide and improve the single purpose of the extension: explaining text you select.</p>

<h2>7. Retention and deletion</h2>
<p>We keep account and usage data while your account is active. Payment records are kept for as long as tax and accounting laws require. You can ask us to delete your account data at any time by emailing [[EMAIL]]. Uninstalling the extension removes locally stored settings and API keys from your browser.</p>

<h2>8. Security</h2>
<p>We use encrypted connections (HTTPS) and limit access to personal data. No system is perfectly secure, so please keep your API keys private.</p>

<h2>9. Your rights</h2>
<p>Under applicable law, including India's Digital Personal Data Protection Act, 2023, you may request access to, correction of, or erasure of your personal data, and may withdraw consent. Email [[EMAIL]] and we will respond within a reasonable time.</p>

<h2>10. Children</h2>
<p>The Service is not intended for children under 18, and we do not knowingly collect their data.</p>

<h2>11. Changes</h2>
<p>If we change this policy we will post the new version here and update the effective date.</p>

<h2>12. Contact and grievance officer</h2>
<p>[[BUSINESS]]<br>[[ADDRESS]]<br>Email: <a href="mailto:[[EMAIL]]">[[EMAIL]]</a><br>Grievance Officer: [[GRIEVANCE]]</p>
""")

pages["refund.html"] = ("Refund & Cancellation Policy", "Refund, cancellation and delivery policy for [[NAME]].", """
<h1>Refund &amp; Cancellation Policy</h1>
<p>Effective date: [[DATE]]</p>

<h2>Free plan</h2>
<p>The free plan costs nothing and has no refunds. You can stop using it at any time.</p>

<h2>Pro plan billing</h2>
<p>Pro is a digital subscription of &#8377;[[PRICE]], prepaid for each billing period. It does not renew automatically unless you set up an automatic payment mandate yourself; otherwise you pay again when you want to continue.</p>

<h2>Cancellation</h2>
<p>You can cancel at any time by emailing [[EMAIL]] or by stopping renewal. After cancelling, you keep Pro access until the end of the period you have already paid for.</p>

<h2>Refunds</h2>
<ul>
<li><strong>First payment:</strong> if you are not satisfied, email us within [[REFUND_DAYS]] days of your first payment and we will refund it in full.</li>
<li><strong>Later payments:</strong> renewals are not refundable once the period has started, except where required by law or where the Service was substantially unavailable.</li>
<li><strong>Duplicate or wrong charges:</strong> if you were charged twice or the wrong amount, we will refund the extra amount.</li>
<li><strong>Payment taken but plan not activated:</strong> email us your registered email, amount, date and UPI transaction reference (UTR). We will activate your plan or refund you.</li>
</ul>

<h2>How refunds are paid</h2>
<p>Approved refunds go back to the original payment method (the UPI account or bank account you paid from). We process them within 5 to 7 business days of approval; your bank may need a few more days to show the credit.</p>

<h2>Delivery</h2>
<p>This is a digital service with no physical shipping. Pro access is activated electronically, normally within minutes after your payment is confirmed.</p>

<h2>How to request a refund</h2>
<p>Email <a href="mailto:[[EMAIL]]">[[EMAIL]]</a> with your registered email address and the payment details. We reply within 2 business days.</p>
""")

os.makedirs(OUT, exist_ok=True)
for fname, (title, desc, body) in pages.items():
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(page(fname, title, body, desc))
import shutil
shutil.copy(os.path.join(HERE, "style.css"), os.path.join(OUT, "style.css"))
open(os.path.join(OUT, ".nojekyll"), "w").close()

# warn about placeholders still present
bad = [k for k, v in cfg.items() if re.search(r"YOUR|example\.com", str(v))]
print("Built", len(pages), "pages into", os.path.abspath(OUT))
if bad:
    print("WARNING: replace these values in config.json before publishing:", ", ".join(bad))
