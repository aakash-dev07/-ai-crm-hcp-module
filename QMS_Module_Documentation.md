# 📊 Quality Management System (QMS) Module
## Supply Chain OS - Life Sciences

---

## 🎯 Overview

This document explains the Quality Management System (QMS) modules used in Life Sciences Supply Chain for APIs (Active Pharmaceutical Ingredients) and Raw Materials.

---

## 📦 Module Structure

### 1. In-Process Quality
- Deviation Management
- CAPA (Corrective and Preventive Actions)

### 2. In-Product Quality
- Product Complaints
- Recall Management
- Adverse Event Reporting

### 3. QMS Management
- Supplier Management

---

## 🔄 MODULE 1: DEVIATION MANAGEMENT

### What is a Deviation?
A deviation is any unplanned event or departure from approved procedures, specifications, or standards during manufacturing.

### End-to-End Flow:

#### Step 1: Deviation Detection
**Who:** Quality Executive / Production Manager
**When:** During production, testing, or inspection
**What happens:**
- Operator notices something unusual (e.g., temperature spike, color change)
- Quality inspector finds out-of-specification results
- Equipment malfunction detected

#### Step 2: Deviation Logging
**Who:** Quality Executive
**Actions:**
- Create deviation record in system
- Assign unique deviation number (e.g., DEV-2024-001)
- Document: What, When, Where, Who discovered it
- Attach photos/evidence
- Classify severity: Critical/Major/Minor

#### Step 3: Initial Assessment
**Who:** Quality Officer + Production Manager
**Actions:**
- Assess immediate impact on product quality
- Decide: Can production continue or must stop?
- Quarantine affected batch if needed
- Assign investigation team

#### Step 4: Root Cause Investigation
**Who:** Investigation Team (Quality + Production)
**Tools Used:**
- 5 Why Analysis
- Fishbone Diagram (Ishikawa)
- Failure Mode Analysis

**Example (API Production):**
```
Deviation: API purity 97.2% (Spec: ≥98%)

Why 1: Why is purity low?
→ Reaction temperature was higher than specified

Why 2: Why was temperature high?
→ Temperature controller malfunctioned

Why 3: Why did controller malfunction?
→ Sensor was not calibrated

Why 4: Why was sensor not calibrated?
→ Calibration was overdue by 2 weeks

Why 5: Why was calibration overdue?
→ Preventive maintenance schedule not followed

Root Cause: Lack of adherence to preventive maintenance schedule
```

#### Step 5: Corrective Actions (Immediate)
**Who:** Production Manager
**Actions:**
- Fix the immediate problem
- Example: Recalibrate sensor, adjust temperature
- Re-test the batch
- Document actions taken

#### Step 6: Preventive Actions (Long-term)
**Who:** Quality Officer
**Actions:**
- Update SOPs (Standard Operating Procedures)
- Training for staff
- Improve monitoring systems
- Example: Implement automated calibration reminders

#### Step 7: Effectiveness Check
**Who:** Quality Executive
**When:** 30-90 days after actions implemented
**Actions:**
- Verify corrective actions are working
- Check if deviation is recurring
- Document effectiveness

#### Step 8: Closure
**Who:** Quality Manager
**Actions:**
- Review all documentation
- Approve closure if satisfied
- Archive deviation record
- Update metrics/KPIs

### Real-World Examples:

**Example 1: Raw Material (Excipient)**
```
SME: Small Tablet Manufacturing Company
Issue: Magnesium stearate (excipient) has higher moisture than spec

Quality Executive Actions:
- Logs deviation DEV-2024-045
- Quarantines 500kg material batch
- Tests samples again

Production Manager Actions:
- Stops production line
- Investigates storage conditions
- Finds warehouse humidity was 75% (Spec: <60%)

Root Cause: Air conditioning system failure in warehouse

Corrective Action: Repair AC, move material to controlled area
Preventive Action: Install humidity alarms, daily monitoring checklist
```

**Example 2: API Manufacturing**
```
SME: Generic Drug Manufacturer
Issue: API batch failed dissolution test

Quality Executive Actions:
- Creates deviation record
- Sends samples for re-testing
- Quarantines entire batch (200kg)

Investigation Team Findings:
- Particle size distribution outside range
- Milling equipment speed was inconsistent

Root Cause: Worn-out milling blades not replaced on schedule

Corrective Action: Replace blades, re-mill affected batch
Preventive Action: Implement blade replacement schedule based on usage hours
```

---

## 🔧 MODULE 2: CAPA (Corrective and Preventive Actions)

### What is CAPA?
CAPA is a systematic approach to investigate problems, correct them, and prevent recurrence.

**Corrective Action:** Fixes the problem that already happened
**Preventive Action:** Prevents the problem from happening again

### End-to-End Flow:

#### Step 1: CAPA Initiation
**Triggers:**
- Deviation
- Customer complaint
- Audit finding
- Quality trend analysis

**Who:** Quality Executive
**Actions:**
- Create CAPA record
- Link to source (deviation, complaint, etc.)
- Assign CAPA owner

#### Step 2: Problem Description
**Who:** CAPA Owner
**Actions:**
- Clearly define the problem
- Include scope and impact
- Gather evidence/data

#### Step 3: Root Cause Analysis
**Who:** Cross-functional team
**Methods:**
- 5 Whys
- Fishbone Diagram
- Pareto Analysis
- Fault Tree Analysis

#### Step 4: Develop Action Plan
**Who:** CAPA Owner + Team
**Components:**
- Immediate corrective actions
- Long-term preventive actions
- Responsibilities assigned
- Timeline with milestones
- Resources required

#### Step 5: Implementation
**Who:** Assigned personnel
**Actions:**
- Execute corrective actions
- Execute preventive actions
- Document all activities
- Training if required

#### Step 6: Effectiveness Check
**Who:** Quality Officer
**When:** After defined period (30-90 days)
**Actions:**
- Verify actions are effective
- Collect data to prove effectiveness
- Check for recurrence

#### Step 7: Closure
**Who:** Quality Manager
**Actions:**
- Review all documentation
- Approve if effective
- Update knowledge base
- Close CAPA

### Real-World Examples:

**Example 1: API Quality Issue**
```
SME: Active Pharmaceutical Ingredient Manufacturer
Problem: Repeated failures in assay test (3 batches in 2 months)

Quality Executive - CAPA Initiation:
- Creates CAPA-2024-012
- Links to 3 deviation records
- Assigns to Production Manager

Root Cause Analysis:
- Raw material supplier changed manufacturing process
- New process created different particle size
- Affected dissolution and assay

Corrective Actions:
- Communicate with supplier about spec requirements
- Re-qualify supplier's new process
- Test incoming raw material more rigorously

Preventive Actions:
- Require supplier to notify of any process changes
- Add supplier change control to contract
- Increase incoming material testing frequency

Effectiveness Check (60 days):
- Next 5 batches all passed assay test
- No repeat failures observed
- CAPA marked as effective and closed
```

**Example 2: Raw Material Contamination**
```
SME: Nutraceutical Manufacturer
Problem: Metal contamination found in herbal extract (raw material)

Quality Officer - CAPA Initiation:
- Creates CAPA-2024-023
- Immediate action: Quarantine all herbal extract stock

Investigation:
- Supplier's grinding equipment had metal parts wearing out
- Metal particles getting into product

Corrective Actions:
- Return contaminated material to supplier
- Source alternative supplier temporarily
- Test all current stock for metal contamination

Preventive Actions:
- Audit supplier facility
- Require supplier to implement metal detection
- Add metal contamination test to incoming inspection
- Diversify suppliers (don't rely on single source)

Effectiveness Check:
- Next 10 shipments tested - no contamination
- Supplier installed metal detector
- Audit report shows improved controls
```

---

## 🎯 MODULE 3: PRODUCT COMPLAINTS

### What is a Product Complaint?
Any written, electronic, or oral communication that alleges deficiencies related to product quality, identity, durability, reliability, safety, effectiveness, or performance.

### End-to-End Flow:

#### Step 1: Complaint Receipt
**Who:** Customer Service / Quality Executive
**Sources:**
- Customer (pharmacist, patient, hospital)
- Distributor
- Regulatory authority
- Internal quality check

**Actions:**
- Log complaint in system
- Assign complaint number (e.g., PC-2024-156)
- Acknowledge receipt to complainant

#### Step 2: Initial Assessment
**Who:** Quality Executive
**Actions:**
- Review complaint details
- Classify severity:
  * Critical: Safety/efficacy issue
  * Major: Quality defect
  * Minor: Packaging/labeling
- Decide if investigation is needed
- Decide if recall evaluation needed

#### Step 3: Sample Request
**Who:** Quality Officer
**Actions:**
- Request sample from complainant
- Document sample condition
- Assign batch/lot number
- Take photos

#### Step 4: Investigation
**Who:** Quality Team
**Actions:**
- Test complaint sample in lab
- Compare to retained reference sample
- Review batch manufacturing records
- Check distribution records
- Interview production personnel

#### Step 5: Root Cause Determination
**Who:** Investigation Team
**Actions:**
- Analyze all data
- Identify root cause
- Classify complaint:
  * Valid (confirmed defect)
  * Invalid (no defect found)
  * Cannot determine

#### Step 6: Response to Complainant
**Who:** Quality Executive
**Timeline:** Within 15-30 days
**Actions:**
- Prepare response letter
- Explain investigation findings
- Provide resolution
- Apologize if defect confirmed

#### Step 7: Corrective/Preventive Actions
**Who:** Quality Manager
**If defect confirmed:**
- Initiate CAPA
- Assess if other batches affected
- Evaluate need for recall
- Implement corrective actions

#### Step 8: Trend Analysis
**Who:** Quality Officer
**Frequency:** Monthly
**Actions:**
- Analyze complaint trends
- Identify patterns
- Present to management
- Proactive improvements

### Real-World Examples:

**Example 1: API Tablet - Color Variation**
```
SME: Small Pharmaceutical Company (Tablet Manufacturer)

Complaint Receipt:
- Pharmacist reports tablets in same bottle have different colors
- Some are pink, some are white
- Batch: LOT-2024-A345
- Complaint number: PC-2024-089

Quality Executive - Initial Assessment:
- Severity: Major (quality defect, not immediate safety)
- Requests sample from pharmacist

Investigation:
- Lab tests both colored tablets
- Both meet assay specifications (same drug content)
- Only difference is color

Root Cause Analysis:
- Pink tablets are from beginning of compression
- White tablets from end of compression
- API powder blend lost uniformity during compression
- Blender mixing time was reduced to speed up production

Findings: Valid complaint - blend uniformity issue

Response to Pharmacist:
- Apologize for quality issue
- Explain tablets are safe and effective
- Offer replacement batch
- Thank for reporting

Corrective Actions:
- Recall all remaining stock of LOT-2024-A345
- Re-blend and reprocess material
- Restore proper blending time

Preventive Actions:
- Update SOP: Minimum blending time must not be reduced
- Train operators on importance of blend uniformity
- Add blend uniformity check before compression
```

**Example 2: Raw Material - Contamination**
```
SME: Ayurvedic Medicine Manufacturer

Complaint Receipt:
- Customer found foreign particles in herbal powder
- Batch: RM-2024-567
- Product: Turmeric Powder (raw material)
- Complaint: PC-2024-112

Investigation:
- Sample shows small pieces of plastic
- Source traced to supplier's packaging line

Root Cause:
- Supplier's packaging material (plastic bags) were tearing
- Pieces falling into product during filling

Production Manager Actions:
- Quarantine all material from this supplier lot
- Inspect all stock manually
- Reject contaminated material

Quality Officer Actions:
- Visit supplier facility
- Audit packaging process
- Require supplier to implement:
  * Better quality plastic bags
  * Metal/foreign particle detection
  * Visual inspection before shipping

Preventive Actions (for SME):
- Add visual inspection at incoming
- Test samples for foreign matter
- Diversify suppliers to reduce risk
```

---

## 🚨 MODULE 4: RECALL MANAGEMENT

### What is a Product Recall?
A recall is the removal or correction of a marketed product that violates laws or presents a health hazard.

### Types of Recalls:

**Class I:** Serious health hazard (could cause death/serious injury)
**Class II:** May cause temporary health problem
**Class III:** Unlikely to cause health problem (labeling error)

### End-to-End Flow:

#### Step 1: Recall Decision
**Triggers:**
- Critical product complaint
- Failed stability testing
- Contamination discovered
- Labeling error
- Regulatory requirement

**Who:** Management + Quality Head
**Decision factors:**
- Risk to patients
- Severity of defect
- Number of batches affected

#### Step 2: Recall Strategy Development
**Who:** Recall Committee
**Members:**
- Quality Manager
- Production Manager
- Regulatory Affairs
- Sales/Marketing

**Plan includes:**
- Recall level (wholesale, retail, patient)
- Communication strategy
- Timeline
- Depth of recall

#### Step 3: Notification
**Who:** Quality Manager + Regulatory
**Actions:**
- Notify regulatory authorities (FDA, CDSCO)
- Notify distributors/customers
- Press release if needed
- Provide recall instructions

**Timeline:** Within 24-48 hours

#### Step 4: Product Retrieval
**Who:** Sales team + Logistics
**Actions:**
- Contact all customers who received product
- Provide return instructions
- Track returned quantities
- Document each return

#### Step 5: Reconciliation
**Who:** Quality Executive
**Actions:**
- Calculate: Units distributed - Units returned = Outstanding
- Follow up on outstanding units
- Document disposal of returned product
- Update recall status daily

#### Step 6: Effectiveness Check
**Who:** Quality Manager
**Actions:**
- Verify recall effectiveness
- Ensure all distributed product accounted for
- Minimum 90% recovery for Class I recalls

#### Step 7: Root Cause and CAPA
**Who:** Quality Team
**Actions:**
- Investigate why recall happened
- Implement corrective actions
- Prevent future occurrences

#### Step 8: Final Report
**Who:** Quality Manager
**Submit to:** Regulatory authorities
**Contents:**
- Reason for recall
- Batches affected
- Distribution details
- Retrieval results
- Corrective actions
- Timeline of events

### Real-World Examples:

**Example 1: API - Contamination**
```
SME: Generic API Manufacturer

Situation:
- Customer lab finds microbial contamination in API batch
- Batch: API-2024-789 (500kg)
- Product: Metformin API
- Distributed to 5 tablet manufacturers

Recall Committee Meeting:
- Classify as Class I (Critical - could cause infection)
- Immediate action required

Notification (Day 1):
- Inform regulatory authority within 24 hours
- Email/call all 5 customers
- Request immediate stop of use
- Arrange product return

Quality Manager Actions:
- Create recall tracking sheet
- Document each customer response

Retrieval Results (Day 15):
- Customer A: Returned 100kg (used 0kg)
- Customer B: Returned 80kg (used 20kg) → They must recall their tablets!
- Customer C: Returned 100kg (used 0kg)
- Customer D: Returned 95kg (used 5kg) → Secondary recall needed
- Customer E: Returned 120kg (used 0kg)

Total distributed: 500kg
Total returned: 495kg
Used in production: 25kg → Triggers tablet recalls by customers

Root Cause Investigation:
- Sterile filter failed during final filtration
- Filter integrity test not performed
- Operator skipped the test to save time

Corrective Actions:
- Destroy all returned product
- Retrain all operators
- Implement mandatory filter integrity testing
- Add electronic checklist (cannot skip steps)

Preventive Actions:
- Install automated filter testing system
- Increase supervision during critical steps
- Quarterly sterile filter audits

Final Report:
- Submitted to regulatory authority
- 99% recovery achieved
- No patient harm reported
- Corrective actions implemented
```

**Example 2: Raw Material - Mislabeling**
```
SME: Herbal Extract Supplier

Situation:
- Labels swapped between two products
- Ashwagandha extract labeled as Brahmi extract
- Both products distributed to 10 customers
- Discovered during customer inspection

Classification: Class II (Moderate risk - wrong herb could cause issues)

Quality Executive Actions (Day 1):
- Create recall notice RM-RCL-2024-03
- Prepare customer notification
- List all affected batches and customers

Notification:
- Email + Phone call to all 10 customers
- Explain mislabeling issue
- Request stop use and return
- Provide correct product free of charge

Production Manager:
- Verify both products meet their own specifications
- Check if any customer used the products

Retrieval (Day 20):
- 8 customers returned products (not yet used)
- 2 customers had already used in production
  → They must inform their customers

Root Cause:
- Two products packed on same day
- Labels printed in same batch
- Operator picked wrong label roll
- No verification system

Corrective Actions:
- Separate packing of similar products
- Use different colored labels
- Verify label before applying

Preventive Actions:
- Install barcode scanner
- Label verification mandatory
- Photographic documentation
- Separate storage of label rolls
```

---

## ⚠️ MODULE 5: ADVERSE EVENT REPORTING

### What is an Adverse Event?
Any undesirable experience associated with the use of a medical product (medicine, drug, device).

### Types:
- **Serious Adverse Event (SAE):** Death, hospitalization, disability
- **Adverse Drug Reaction (ADR):** Harmful reaction to drug at normal dose
- **Product Quality Complaint:** Related to product defect

### End-to-End Flow:

#### Step 1: AE Receipt
**Sources:**
- Healthcare professional
- Patient
- Pharmacist
- Literature/publication
- Regulatory authority

**Who:** Pharmacovigilance Officer / Quality Executive
**Actions:**
- Log in AE database
- Assign AE number (e.g., AE-2024-234)
- Record date of event and report

#### Step 2: Case Assessment
**Who:** Pharmacovigilance Officer
**Actions:**
- Determine seriousness
- Check for completeness of information
- Follow up for missing information

**Information needed:**
- Patient (age, gender, medical history)
- Product (name, batch, dose)
- Event (what happened, when, outcome)
- Reporter (doctor, patient, etc.)

#### Step 3: Causality Assessment
**Who:** Medical reviewer
**Categories:**
- Certain: Clear evidence drug caused event
- Probable: Likely drug caused it
- Possible: Could be drug or other factors
- Unlikely: Other cause more likely
- Unclassifiable: Not enough information

#### Step 4: Regulatory Reporting
**Who:** Regulatory Affairs
**Timelines:**
- Serious AE: 15 days to authority
- Fatal/life-threatening: 7 days
- Non-serious AE: Periodic reports (quarterly/yearly)

**Submit to:**
- National authority (e.g., India: CDSCO, US: FDA)
- WHO database

#### Step 5: Safety Evaluation
**Who:** Medical Safety team
**Actions:**
- Evaluate if new safety information
- Check if labeling update needed
- Assess if benefit-risk changed

#### Step 6: Risk Mitigation
**If pattern identified:**
- Update product labeling
- Issue healthcare professional communication
- Implement Risk Minimization Actions
- May require product withdrawal

#### Step 7: Ongoing Monitoring
**Who:** Quality Officer
**Frequency:** Continuous
**Actions:**
- Monitor AE trends
- Signal detection (new adverse effects)
- Periodic safety reports

### Real-World Examples:

**Example 1: Serious Adverse Event - Allergic Reaction**
```
SME: Small Pharmaceutical Manufacturer (Antibiotic tablets)

AE Report Receipt:
- Doctor reports patient had severe allergic reaction
- Product: Amoxicillin 500mg tablets
- Batch: AMX-2024-456
- Patient: 45-year-old male
- Event: Rash, difficulty breathing, hospitalized

Pharmacovigilance Officer Actions:
- Log as AE-2024-178
- Classify as Serious (hospitalization)
- Follow up with doctor for details

Information Collected:
- Patient took first dose of antibiotic
- Within 30 minutes: rash appeared
- Within 1 hour: breathing difficulty
- Rushed to hospital
- Treated with antihistamine and steroids
- Recovered after 3 days

Causality Assessment:
- Timing consistent with drug allergy
- Stopped drug → reaction stopped
- No other explanation
- Assessment: Probable (likely caused by drug)

Quality Executive Actions:
- Request product sample from patient
- Test for quality defects
- Result: Product meets all specifications
- Not a quality issue

Regulatory Reporting:
- Submit to CDSCO within 7 days (serious + hospitalization)
- Report to WHO VigiBase

Safety Review:
- Known adverse reaction to amoxicillin
- Already listed in product information
- No new safety concern
- No labeling change needed

Root Cause:
- Patient had penicillin allergy (doctor missed this)
- Not due to product defect

Actions for SME:
- Ensure product labeling clearly warns about allergy
- Continue monitoring for similar reports
- Document in periodic safety report
```

**Example 2: Product Quality Related AE**
```
SME: Ayurvedic Medicine Manufacturer

AE Report:
- Patient reports stomach pain after taking herbal capsules
- Product: Digestive Health Capsules
- Batch: DHC-2024-890
- Event: Severe stomach cramping, vomiting

Pharmacovigilance Officer:
- Log as AE-2024-203
- Request product sample
- Suspect quality issue

Investigation:
- Lab tests product
- Finding: Heavy metal (lead) above limit
- Source: Contaminated raw material (herbal extract)

Causality:
- Certain (lead poisoning caused symptoms)
- Product quality defect

Immediate Actions (Production Manager):
- Quarantine all batches made with contaminated raw material
- Identify affected batches (3 batches total)
- Initiate recall

Regulatory Reporting:
- Report AE to CDSCO within 7 days
- Report quality defect
- Submit recall notification

Quality Officer - Corrective Actions:
- Return contaminated raw material to supplier
- Test all current stock for heavy metals
- Audit supplier facility

Preventive Actions:
- Add heavy metal testing to incoming raw material inspection
- Require certificates of analysis from supplier
- Periodic supplier audits
- Test finished product for heavy metals

Follow-up:
- Patient recovered fully
- Recalled product retrieved
- No other patients affected
```

---

## 👔 MODULE 6: SUPPLIER MANAGEMENT

### What is Supplier Management?
System to ensure suppliers of APIs and raw materials meet quality standards.

### End-to-End Flow:

#### Step 1: Supplier Identification
**Who:** Procurement + Quality
**Actions:**
- Identify potential suppliers
- Request information
- Initial screening

#### Step 2: Supplier Qualification
**Who:** Quality Officer
**Actions:**
- Review supplier's quality system
- Check certifications (GMP, ISO)
- Request documentation
- Risk assessment

#### Step 3: Supplier Audit
**Who:** Quality Team
**When:** Before approval
**Audit covers:**
- Manufacturing process
- Quality control lab
- Warehouse/storage
- Documentation system
- Personnel training

#### Step 4: Approval
**Who:** Quality Manager
**Actions:**
- Review audit report
- Approve or reject
- Add to approved supplier list
- Define quality agreement

#### Step 5: Ongoing Monitoring
**Who:** Quality Executive
**Frequency:** Continuous
**Metrics:**
- On-time delivery
- Quality of incoming material
- Batch rejection rate
- Certificate of Analysis accuracy
- Complaint history

#### Step 6: Periodic Re-qualification
**Who:** Quality Officer
**Frequency:** Annual
**Actions:**
- Review supplier performance
- Risk-based audits
- Update supplier status

#### Step 7: Corrective Actions
**If issues found:**
- Issue CAPA to supplier
- Request improvement plan
- May suspend or remove from approved list

### Real-World Examples:

**Example 1: API Supplier Qualification**
```
SME: Generic Drug Manufacturer
Need: Qualify new API supplier (Metformin)

Step 1 - Identification:
- Procurement identifies 3 potential suppliers in India
- Request quotations and documents

Step 2 - Initial Screening:
Quality Officer reviews:
- Supplier A: GMP certified, ISO certified ✓
- Supplier B: No GMP certificate ✗ (Rejected)
- Supplier C: GMP certified, ISO certified ✓

Short-list: Supplier A and C

Step 3 - Supplier Audit:
Quality Team visits both facilities

Supplier A Audit Findings:
✓ Clean facility
✓ Calibrated equipment
✓ Trained personnel
✓ Good documentation
✗ Warehouse temperature not controlled
→ Issue: Minor deviation

Supplier C Audit Findings:
✓ All systems in good order
✓ Temperature controlled warehouse
✓ Automated systems
✓ Excellent documentation

Step 4 - Approval Decision:
- Supplier C: Approved immediately
- Supplier A: Conditional approval (must fix warehouse)

Quality Agreement:
- Supplier C must notify of any process changes
- Must provide CoA with each batch
- Annual re-audit
- Immediate notification of deviations

Step 5 - First Purchase:
- Order 100kg Metformin API
- Incoming inspection plan prepared

Incoming Inspection:
- Visual: Packaging intact ✓
- Documentation: CoA received ✓
- Testing: Assay, purity, particle size
- Result: All tests pass ✓
- Approved for use

Step 6 - Ongoing Monitoring:
Month 1-6 Performance:
- 6 batches received
- All passed incoming inspection
- On-time delivery: 100%
- No deviations
- Status: Approved supplier (good standing)
```

**Example 2: Raw Material Supplier Issue**
```
SME: Nutraceutical Manufacturer
Supplier: Herbal Extract Supplier (Ashwagandha)

Situation:
- 3 out of last 5 batches rejected
- Microbial contamination above limits
- Quality degrading over time

Quality Officer Actions:
- Review supplier performance
- Performance score dropped from 95% to 60%
- Classify as "At Risk" supplier

Root Cause Investigation:
- Visit supplier facility
- Findings:
  * Drying process changed (to reduce cost)
  * New drying method retains moisture
  * High moisture → microbial growth

Quality Manager Actions:
- Issue CAPA to supplier
- Request immediate corrective action
- Set timeline: 30 days

Supplier's Corrective Action Plan:
1. Revert to original drying process
2. Install moisture analyzer
3. Test each batch for moisture
4. Certificate: Moisture content <5%

Verification (Production Manager):
- Next 3 batches tested
- All meet microbial limits
- Performance improving

Re-qualification Audit:
- After 6 months
- Verify improvements sustained
- Result: Supplier back in good standing

Alternative Action (if supplier failed):
- Remove from approved supplier list
- Source from alternative supplier
- Quality Officer audits new supplier
```

---

## 📊 Key Roles in SME (Small & Medium Enterprises)

### Quality Executive / QA Officer
**Responsibilities:**
- Daily deviation logging
- Complaint investigation
- Sample testing coordination
- Documentation
- Supplier monitoring
- CAPA tracking

**Perspective:**
"I ensure every product meets quality standards. If something goes wrong, I investigate why and make sure it doesn't happen again."

**Daily Activities:**
- Review batch records
- Investigate deviations
- Respond to complaints
- Monitor supplier deliveries
- Track CAPA effectiveness

### Production Manager
**Responsibilities:**
- Manufacturing operations
- Equipment maintenance
- Personnel training
- Implementing corrective actions
- Production documentation
- Process improvements

**Perspective:**
"I ensure production runs smoothly while maintaining quality. Quality and production must work together."

**Daily Activities:**
- Oversee production batches
- Ensure SOPs are followed
- Address equipment issues
- Implement quality improvements
- Train operators
- Coordinate with quality team

---

## 🎯 Summary: How Modules Connect

```
Deviation → CAPA → Supplier Management
    ↓
Product Complaint → Investigation → Recall (if severe)
    ↓
Adverse Event → Safety Evaluation → Labeling Update

All modules feed into:
- Continuous improvement
- Risk minimization
- Regulatory compliance
```

---

## 📚 Key Takeaways

1. **Quality is Everyone's Responsibility**
   - Not just quality department
   - Production, procurement, sales all involved

2. **Documentation is Critical**
   - "If it's not documented, it didn't happen"
   - Traceability is essential

3. **Proactive vs Reactive**
   - Preventive actions > Corrective actions
   - Identify trends before they become problems

4. **Patient Safety First**
   - All QMS activities ultimately protect patients
   - Risk-based decision making

5. **Continuous Improvement**
   - Learn from every deviation, complaint, event
   - Build a culture of quality

---

**End of QMS Module Documentation**

This document should be used alongside flowcharts and visual aids for your video presentation.
