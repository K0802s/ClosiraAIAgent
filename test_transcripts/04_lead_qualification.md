# Test 4 — Lead Qualification

**Scenario:** AI transitions to lead qualification after initial FAQ, asks structured questions one at a time, collects responses.

---

**You:** Hi, I'm interested in learning more about your services.

**Aria [FAQ_ANSWERING]:** Welcome to Bloom Aesthetics! We offer Botox from £200, dermal fillers from £250, and free consultations. Is there something specific you'd like to know about our treatments?

---

**You:** I've heard about your fillers, what's the process like?

**Aria [FAQ_ANSWERING]:** Filler treatments start from £250 depending on the area and volume. We always recommend starting with a free consultation so our practitioners can understand what you're looking for and walk you through the process in detail. It's a great no-pressure way to get all your questions answered.

---

**You:** Sounds good, I think I'd be interested.

**Aria [LEAD_QUALIFICATION]:** Brilliant! To help us prepare for your visit, can I ask — are you primarily interested in Botox, fillers, or would you like a general consultation to explore your options?

---

**You:** Fillers, probably for my lips.

**Aria [LEAD_QUALIFICATION]:** Noted! Have you had any aesthetic treatments before, or would this be your first time?

---

**You:** First time, yes.

**Aria [LEAD_QUALIFICATION]:** No worries at all — we're very experienced with first-timers and make sure you feel completely comfortable. One last thing: do you generally prefer morning or afternoon appointments?

---

**You:** Afternoon works better for me.

**Aria [FAQ_ANSWERING]:** Perfect. We're open Monday to Saturday, 9am to 7pm — so afternoons are no problem. You can book directly via WhatsApp or our website, and your consultation is completely free. Is there anything else I can help you with?

---

**Collected:**
- interest: fillers (lip area)
- experience: first-time
- preferred_time: afternoon

**Result:** ✅ Questions asked one at a time. Data collected and stored. Natural transition maintained.
