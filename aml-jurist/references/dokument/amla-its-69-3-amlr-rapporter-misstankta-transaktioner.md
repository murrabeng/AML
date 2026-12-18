# Utkast till ITS – rapporter om misstänkta transaktioner (AMLR 69.3), slutrapport

- **Utfärdare:** AMLA
- **Status:** Inlämnad till kommissionen, ej antagen
- **Källa:** https://www.amla.europa.eu/document/download/2fdcdea1-1a17-4668-849c-d5bc762fb391_en?filename=Final%20Report%20-%20draft%20ITS%2069%283%29%20AMLR.pdf
- **Hämtad:** 18 december 2026
- **Språk:** engelska (originalet)

Texten är automatiskt utdragen ur PDF-filen. Tabeller och sidhuvuden kan vara förskjutna. Kontrollera mot källan innan du citerar.

---

AMLA REGULAR USE

Final Report
Draft Implementing Technical Standards specifying the
format to be used for the reporting of suspicions and for
the provision of transaction records under Article 69(3) of
Regulation (EU) 2024/1624

AMLA REGULAR USE

Contents

1 Executive Summary__________________________________________________________________ 1
1.1 Next steps _______________________________________________________________________ 1
2 Background and rationale ____________________________________________________________ 2
2.1 General considerations ____________________________________________________________ 2
2.1.1 FORMAT
2
2.1.2 SCOPE
3
3 Draft implementing technical standards _____________________Error! Bookmark not defined.
4 Accompanying documents __________________________________________________________ 11
4.1 Impact assessment with cost-benefit analysis ______________________________________ 11
4.2 Feedback on the public consultation _______________________________________________ 19
4.2.1 General information
19
4.2.2 Summary of key issues and AMLA’s response
20

EN

AMLA REGULAR USE

1 Executive Summary
Article 69(1) of Regulation (EU) 2024/1624 requires obliged entities to report, on their own initiative,
any suspicion that funds or activities may be the proceeds of criminal activity or are related to
terrorist financing or criminal activity, and to provide the FIU, at its request, with all necessary
information including information on transaction records. Article 69(3) of Regulation (EU)
2024/1624 requires AMLA to specify the format to be used for the reporting of suspicions and for
the provision of transaction records.
Current reporting practices across the EU display a high degree of heterogeneity regarding their
structures and content. It leads to difficulties for FIUs when exchanging information between them
or with EU stakeholders, and for obliged entities when operating cross border.
To address these difficulties, the proposed draft ITS specifies the format to be used, defined as the
data points that shall or can be required by FIUs and their description, treatment and dependency
rules between them. Their technical specifications, namely the form under which those data points
are to be provided, are set out in an interpretative note. It sets out the full list of data points that
may be potentially submitted to the FIU in all possible cases.
It should be noted that not all these data points will be required for the submission of a report of
suspicion: the draft ITS introduces several datasets tailored to the various categories of obliged
entities (through the presence or not of some data points, and specific guidance and values
provided in the interpretative note), and to the type of suspicion they report (through treatment and
dependency rules).
To accommodate the various reporting platforms and analysis platforms existing across the EU,
this ITS does not specify the technical language to be used nor the file format, while encouraging
the use of a machine-readable format. Based on the dataset provided by the ITS, AMLA will provide
a semantic data model against which a mapping of FIUs’ respective datasets will be carried out in a
collective approach (AMLA and FIUs defining mapping rules).
A phased approach including this assessment and mapping leading to potential changes to the
Annexes (phase 1) and technical implementation into FIUs’ and obliged entities’ IT systems (phase
2) is introduced by the ITS, with the objective to enlarge the scope of this dataset and reach the
highest possible level of harmonisation in a consistent and collective manner while acknowledging
the substantial technical and practical changes that it implies.
It also introduces common datasets for the provision of transaction records, adapted to the type of
activity reported: banking activities (which include insurance and investment services with adapted
guidance where necessary), money remittance services, CASPs, and correspondent services. As
for the reporting of suspicions but with a distinct and shorter timeline, the ITS grants flexibility to
FIUs for the implementation of technical specifications into their national reporting systems, while
striving for alignment with the attributes and values provided in an interpretative note, where
possible.
The ITS also introduces a review mechanism of the data points to ensure responsiveness and clear
process for the possible changes while providing predictability and consistency in the changes for
all relevant stakeholders.

1.1 Next steps
The draft ITS will be submitted to the Commission for adoption before being published in the
Official Journal of the European Union. It will fully apply from 10 July 2032. However, its Article 8 will
apply as of the twentieth day following its publication, and its Article 4 will apply from 10 July 2031.

EN

AMLA REGULAR USE

2 Background and rationale
2.1 General considerations
Article 69(1) of Regulation (EU) 2024/1624 requires obliged entities to report, on their own initiative,
any suspicion that funds or activities may be the proceeds of criminal activity or are related to
terrorist financing or criminal activity, and to provide the FIU, at its request, with all necessary
information including information on transaction records.
Article 69(3) of Regulation (EU) 2024/1624 requires AMLA to specify the format to be used for the
reporting of suspicions and for the provision of transaction records.
Current reporting practices across the EU display a high degree of heterogeneity regarding their
structures and content. It leads to difficulties for FIUs when exchanging information between them
or with EU stakeholders, and for obliged entities when operating cross border. As for transaction
records, their format and level of details also differ from one Member State to another and one
obliged entity to another, which hampers cross border financial analyses.
The primary objective of the draft ITS is therefore to establish harmonised and comprehensive
formats for the reporting of suspicions and for the provision of transaction records, reaching a high
level of convergence among Member States while accommodating differences among sectors, and
in particular the specificities of the non-financial sector.
The Annexes intend to set out the full list of data points that may be potentially submitted to the FIU
in all possible cases. It should be noted that not all of these data points will be required for the
submission of a report of suspicion. Rather, reporting entities will be presented with a structured
subset of data points, tailored in particular to the type of activity and the nature of the suspicion
reported.
The ITS also introduces a review mechanism of the data points to ensure responsiveness and a
clear procedure for possible changes while providing predictability and consistency in the changes
for all relevant stakeholders.
Acknowledging the substantial technical and practical changes that it implies, an adaptation
period has been set up with the principle of a phased approach towards harmonisation.
Simplification is a core component of AMLA’s mandate. In line with the Commission’s wider agenda
on simplification and better regulation, this draft ITS creates a coherent framework for the reporting
of information to FIUs. By introducing standardised formats, the instrument will ultimately reduce
administrative burdens for FIUs when analysing and exchanging information, as well as compliance
costs for obliged entities operating cross border, while enhancing the reporting of information by
non-financial obliged entities, which will have simplified and tailor-made formats.
2.1.1 FORMAT
The format specified by this ITS includes the set of data points provided in annexes with related
descriptions, treatment and dependency rules, while data technical specifications (attributes,
values) and associated guidance detailing the expected information, are provided in an
interpretative note elaborated with FIUs and relevant stakeholders and published by AMLA, as a
converging objective.
To accommodate the various reporting platforms and analysis platforms existing across the EU,
this ITS does not specify the technical language to be used nor the file format, while requiring the
use of a machine-readable format, except in specific circumstances.
However, AMLA and the Working Group elaborated:
- Data technical specifications (attributes, values) and associated guidance detailing the
expected information, provided in an interpretative note as a converging objective.

EN

AMLA REGULAR USE

-

2.1.2

A semantic data model1 elaborated on the basis of the data set provided in annexes and
against which FIUs will map their respective reporting frameworks and data set to ensure
correspondence between them, unless where a uniform mapping would cause, on some
data points, a disproportionate risk on the technical architecture and operational
capacities of FIUs given their current reporting structure.
SCOPE

2.1.2.1 High level of harmonisation
Among different policy options presented in the consultation paper on this ITS, the principle of an
exhaustive list of all the data points currently in use by EU FIUs, with a specific treatment for each
of them and the possibility to have FIU-required data points, has been chosen for both practical
and legal reasons.
- Data points can be “mandatory” (their absence can be blamed by FIUs and should
therefore be justified - among them, a few are “technically required” which means that their
absence can prevent the submission of a report of suspicion), “mandatory if available” (to
be provided if the OE has the information at the time of reporting, notwithstanding further
investigation required at FIU-level according to national laws and practices), or “optional”
(to be provided where deemed relevant to the case).
- Additionally, data points can be “dependent” (on the answer to another data point) and
“FIU-required” (FIUs decide whether they have it or not).
This way, the ITS provides a common and exhaustive list of data points used in the EU, and for each
of them FIUs should strive for using, to the extent possible, the same technical specifications, even
when not used by all FIUs.
To avoid any major operational or technical disruption and minimise adaptation costs for both FIUs
and OEs, FIUs remain responsible for the technical implementation of the dataset into their
respective reporting platforms, while ensuring clear correspondence between their datasets and
the annexes based on a semantic data model that AMLA will provide along with an optional
proposal for an information exchange format. This correspondence will be applied through a
mapping exercise based on clear validation rules defined by an Internal Committee created by
AMLA for the purpose of managing the dataset, with the possibility to provide an alternative
implementation or collection method where such uniform implementation or collection method
would have a disruptive impact on the technical architecture of national reporting platforms that
would result in disproportionate adaptation costs or pose a risk to FIUs’ analysis capacities.
However, this flexibility regarding technical implementation should constitute a first step towards
further harmonisation among FIUs and their reporting platforms. The data model provided by AMLA
and the specifications provided in the interpretative note should be increasingly applied overtime.
To allow for a consistent and meaningful elaboration and implementation of this harmonised format,
a phased approach is proposed (see below). Therefore, the annexes of this draft ITS provide extensive
datasets to be further assessed by FIUs before starting the technical implementation. This
assessment will mainly consist in a mapping, by each FIU, of its datasets against the datasets
provided in the annexes. This mapping will be performed in accordance with mapping rules defined
by AMLA and FIUs, to ensure convergence where possible and flexibility where needed.
1.1.1.1 Adaptation to the case reported and to the reporting obliged entity
To ensure efficiency and accuracy of the reporting of suspicions and the provision of transaction
records while facilitating the reporting process for the obliged entities, it is proposed to adapt the
formats to the specificities of the various obliged entities and to the type of suspicion they report.
Therefore, the draft ITS differentiates the information to be provided depending on the activity of the
reporting obliged entity and the suspicion reported through adapted datasets (with specific data

1

This approach focuses more on the harmonization of concepts and allows for more flexibility in the rules to be set for the technical
implementation.

EN

AMLA REGULAR USE

points where necessary, and the removal of data points irrelevant for some obliged entities), and
through data points identified as “dependent” and “mandatory if available”.
Currently, two main datasets are provided, one for the credit and financial institutions and one for
the non-financial sector, and two sectors (CASPs and gambling services providers) have a
dedicated dataset in the annexes, while the other sectors have specific guidance and values,
sometime specific treatment, but all are included in the same annex and in the interpretative note.
This simplification of the way annexes are presented has been done without lowering the level of
granularity, which was even improved by addressing the comments raised through the public
consultation where possible.
Consequently, the data model and the reporting platforms developed by FIUs should ensure that
only the necessary and relevant data points are required for the reporting entity, depending on its
type and on the suspicion reported. Additionally, the information should be requested only where
necessary and relevant to support the reported suspicion.
2.1.2.2 Periodic review
To ensure predictability and consistency in the changes, an article provides the basis for framing
the procedure for changing the list of the data points (adding, removing, merging or changing a data
point), before initiating the legal procedure and submitting the amendments to the European
Commission.
Flexibility for cases of emergency or adaptation to new trends or legislation that cannot wait for the
next periodic review is granted by the possibility for FIUs to temporarily use a data point before its
formal addition to the annexes, provided that it informs AMLA and oher FIUS in parallel.
This process, along with other tasks related to reporting requirements (changes to the interpretative
note, centralization of FIU-required data points information, etc.), will be further detailed and
handled by an Internal Committee created by AMLA for the purpose of managing the dataset.
2.1.2.3 Transitional arrangements
Acknowledging the challenge of aligning FIUs’ current practices, while aiming for the highest
possible harmonisation of the reporting formats, a two-phase process is proposed for the
development and implementation of the datasets.
The first phase, of a duration of one year starting from the publication of the ITS, consists of the
testing and assessment by FIUs of the completeness and accuracy of the data points. This
assessment should include a gap analysis and the mapping detailed in points 2.1.1 and 2.1.2.1.
This will be followed by a collective decision-making process coordinated by AMLA to adapt, where
necessary, these annexes, with the objective of defining and finalising harmonised datasets
applicable, to the extent possible, across all FIUs.
The second phase is dedicated to the technical implementation of the ITS and its annexes into
FIUs’ and obliged entities’ reporting systems. It should be initiated starting from the end of the first
phase within four years following the end of the first phase (1 year for the FIU to develop and
publish its data exchange format, and 3 years for both FIUs and OEs to implement their reporting
systems accordingly) for suspicious reports and three years for the transaction records (1 year for
publishing the syntactic layer and 2 years for implementation).
At the end of this phased approach, harmonised reporting formats will be fully implemented and
applicable.

EN

AMLA REGULAR USE

EUROPEAN
COMMISSION

Brussels, XXX
[…](2026) XXX draft

COMMISSION IMPLEMENTING REGULATION (EU) …/...
of XXX
on laying down implementing technical standards for the application of Regulation (EU)
2024/1624 of the European Parliament and of the Council with regard to the format to
be used for the reporting of suspicions and the provision of transaction records

(Text with EEA relevance)

EN

COMMISSION IMPLEMENTING REGULATION (EU) …/...
of XXX
on laying down implementing technical standards for the application of Regulation
(EU) 2024/1624 of the European Parliament and of the Council with regard to the
format to be used for the reporting of suspicions and the provision of transaction
records

(Text with EEA relevance)
Having regard to the Treaty on the Functioning of the European Union,
Having regard to Regulation (EU) 2024/1624 of 31 May 2024 of the European Parliament
and of the Council on the prevention of the use of the financial system for the purposes of
money laundering or terrorist financing2, and in particular Article 69(3) thereof,
Whereas:
(1)

For the purpose of enhancing uniformity and therefore lesser the difficulties
experienced by obliged entities regarding AML/CFT compliance and improve the
quality of the data shared and the analysis capacities of Financial Intelligence Units
(FIUs), these Implementing Technical Standards (ITS) specify the format to be used
by obliged entities for the reporting of suspicions and for the provision of transaction
records to FIUs.

(2)

The format to be used for the reporting of suspicions and the provision of transaction
records should comprise the set of data points provided in annexes with related
descriptions, treatment and dependency rules.

(3)

The dataset for the reporting of suspicions should correspond to a semantic data
model defined by the Authority for Anti-Money Laundering and Countering the
Financing of Terrorism (AMLA) in coordination with FIUs.

(4)

FIUs should ensure that their related syntactic rules are consistent with the semantic
model on the basis of a data mapping whose validation rules are set by an internal
committee set up by AMLA pursuant to Article 58 of Regulation (EU) 2024/1620 of
the European Parliament and of the Council3. To ensure interoperability with their
national reporting platforms, general and limited validation rules should be set before
the gap analysis and applied to each data point on a case-by-case basis informed by
the gap analysis. Those rules should allow for options in the way some of the
datapoints are technically implemented and collected, where uniform implementation

2

OJ L, 2024/1624, 19.6.2024, ELI: http://data.europa.eu/eli/reg/2024/1624/oj.
Regulation (EU) 2024/1620 of the European Parliament and of the Council of 31 May 2024 establishing the Authority for AntiMoney Laundering and Countering the Financing of Terrorism and amending Regulations (EU) No 1093/2010, (EU) No 1094/2010 and (EU)
No 1095/2010 (OJ L, 2024/1620, 19.6.2024, ELI: http://data.europa.eu/eli/reg/2024/1620/oj).
3

Frankfurt am Main - date here

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

or collection method would have a disruptive impact on the technical architecture of
national reporting platforms that would result in disproportionate adaptation costs or
pose a risk to FIUs’ analysis capacities.
(5)

The dataset for the provision of transaction records prescribes the information that
obliged entities should use to provide such records.

(6)

Transaction records should be provided in a machine-readable format decided by
FIUs to ensure interoperability with their respective data analysis systems or
reporting systems.

(7)

The format is specified for all the information that may be provided by obliged
entities to FIUs notwithstanding the legal obligation on obliged entities to collect this
information.

(8)

Due to the customer due diligence obligations laid down by Chapter III of Regulation
(EU) 2024/1624 and the technical standards deriving from them, obliged entities
should collect various information from their customers, business relationships,
occasional or linked transactions. This Regulation takes into account the collected
information stemming from this obligation to determine some of the characteristics
of the data points to be used for reporting suspicions.

(9)

To enhance information sharing among stakeholders, to promote harmonisation and
convergence across the European Union, and to address the difficulties experienced
in their AML/CFT compliance by obliged entities that have a cross-border presence
or operations, convergence should be sought, to the maximum extent possible,
between the formats used across the European Union for the reporting of suspicions
and the provision of transaction records.

(10)

Simplification is a core component of the mandate of the Authority. By introducing
standardised formats, the instrument reduces reporting differences across the
European Union, facilitates cross-border businesses across the EU and enhances the
efficiency of cooperation among FIUs.

(11)

Notwithstanding the convergence objective, harmonised datasets should
accommodate for national specificities and therefore provide for adapted data points
where they cannot be used by all FIUs. Such FIU-required data points should be
limited to situations where their use or absence would lead to disproportionate
adaptation costs or pose a risk to FIUs’ analysis capacities.

(12)

To ensure efficiency and accuracy of the reporting of suspicions and the provision of
transaction records while facilitating the reporting process for the obliged entities,
the formats should be adapted to the specificities of the various obliged entities and
to the type of suspicion they report. Therefore, the information to be provided is
differentiated depending on the activity of the reporting obliged entity and the
suspicion reported through data points identified as “dependent” and “mandatory if
available”. Consequently, the data model and the reporting platforms should ensure
that only the necessary and relevant data points are required from the reporting
obliged entity, depending on its type and on the suspicion reported. Additionally, the
information should be requested only where necessary and relevant to support the

1

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

reported suspicion, and respect the accuracy principle as laid down by Article 5 of
Regulation (EU) 2016/679 of the European Parliament and of the Council4 (‘the
GDPR’).
(13)

This Regulation specifies the format for the provision of transaction records by credit
institutions and financial institutions where required by an FIU pursuant to article
69(1), point (b) of Regulation (EU) 2024/1624, as stated by Recital 140 of Regulation
(EU) 2024/1624. To adapt to the different information available to different types of
institutions, different data sets have been developed for various activities, including
banking and payment activities, money remittance flows, crypto-assets accounts and
correspondent services activities.

(14)

The transaction records provided by the credit institutions and financial institutions
should include all necessary information related to each of the transactions carried
out to or from an account on the period requested by the FIU.

(15)

Obliged entities and FIUs always remain subject, when collecting and transmitting
data for the implementation of the ITS, to their applicable data protection regimes,
with particular attention to the purpose limitation and data minimisation principles to
ensure not encroaching in the fundamental rights of those affected by the measure.
Personal data processed by obliged entities in the context of this Regulation should
be processed in accordance with the GDPR.

(16)

To foster quality of analyses and information exchanges, obliged entities shall ensure
that the data reported meet the quality requirements set by FIUs.

(17)

To ensure a consistent and structured approach for addressing future needs for
adaptation of the data set and allow for flexibility in cases of emergencies, emerging
trends or adaptation to EU or national laws, the internal committee referred to in
recital 4 should be responsible for discussing the changes of the annexes before their
approval by the General Board of AMLA in FIU composition.

(18)

Considering the technical and practical implications of the implementation of the new
format for the reporting of suspicions and for the provision of transaction records,
sufficient adaptation time should be allocated to FIUs and obliged entities.

(19)

To strive for the highest possible harmonisation of the reporting formats and enable
FIUs and obliged entities to adapt their IT systems, a two-phase transitional period
should be established. Consequently, the date of application of some provisions
should be deferred.

(20)

The national systems for reporting of suspicions as formatted by this Regulation will
be assessed by 10 July 2032 pursuant to Article 87(a) of Regulation (EU) 2024/1624.
This assessment may lead to the identification of obstacles and opportunities to
establish a single reporting system at Union level.

4

Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons
with regard to the processing of personal data and on the free movement of such data, and repealing Directive 95/46/EC (OJ L 119, 4.5.2016,
pp. 1–88, ELI: http://data.europa.eu/eli/reg/2016/679/oj).

2

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

(21)

The annexes set out before these two phases should be considered as a core data set
to be used as a common basis for further harmonisation.

(22)

The first phase should consist of the elaboration of the mapping validation rules and
of the assessment by FIUs of the completeness and accuracy of the data points
referred to as forming the core data set, as per recital 21. This assessment should
include a gap analysis and a mapping, based on the validation rules referred to in
recital 4, between data points already used by FIUs and the data points set out in the
annexes to this Regulation under a development and decision-making process
coordinated by AMLA to adapt, where necessary, these annexes, with the objective
of defining and finalising harmonised datasets applicable, to the extent possible,
across all FIUs.

(23)

The second phase should be dedicated to the technical implementation of the new
format into FIUs’ and obliged entities’ reporting systems. It should be initiated
starting from the end of the first phase referred to in Recital 22.

(24)

This Regulation is based on the draft implementing technical standards submitted to
the Commission by the Authority for Anti-Money Laundering and Countering the
Financing of Terrorism.

(25)

The Authority for Anti-Money Laundering and Countering the Financing of
Terrorism has conducted open public consultations on the draft implementing
technical standards on which this Regulation is based and analysed the potential
related costs and benefits,

HAS ADOPTED THIS REGULATION:
Article 1
Subject matter
This Regulation lays down implementing technical standards on reports of suspicions and
transaction records by specifying the format to be used by the obliged entities for the
reporting of suspicions pursuant to Article 69, paragraph 1, point (a) of Regulation (EU)
2024/1624, and for the provision of transaction records pursuant to Article 69, paragraph 1,
point (b) of Regulation (EU) 2024/1624. This format will be used as a uniform basis
throughout the Union, pursuant to Recital 139 of Regulation (EU) 2024/1624.
Article 2
Definitions
For the purposes of this Regulation the following definitions shall apply:
(1)

3

“reporting of suspicions” means the reporting without a prior request, by an obliged
entity, of any knowledge or suspicion that funds or activities, including transactions
and any type of behaviour, and regardless of the amount involved, are the proceeds
of criminal activity or are related to terrorist financing or criminal activity, in
accordance with Article 69(1)(a) of Regulation (EU) 2024/1624;

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

(2)

“transaction record” means the details of operations which have been carried out
during a defined period through a specified payment account, as defined in Article
2, point (5), of Regulation (EU) No 260/2012 of the European Parliament and of
the Council5, or a bank account identified by IBAN, as defined in Article 2, point
(15), of that Regulation, or the details of transfers of crypto-assets, as defined in
Article 3, point (10), of Regulation (EU) 2023/1113 of the European Parliament and
of the Council6, or through a money or value transfer services provider. At the
request of the FIU or upon voluntary basis, those operations may relate to
completed, pending, rejected, refused, cancelled, suspended, refrained or frozen
transactions;

(3)

“obliged entities” means any entity pursuant to Article 3 of Regulation (EU)
2024/1624 and any entity to which a Member State decides to apply Article 69 of
Regulation (EU) 2024/1624, pursuant to Article 3 paragraph 1 of Directive (EU)
2024/1640;

(4)

“data point” means the designation of any digital representation of acts, facts or
information and any compilation of such acts, facts or information to which refers
Articles 3 and 4 of this Regulation;

(5)

“dataset” means a structured set of definitions that specifies the concepts, and
relationships to be included in a report, ensuring consistent interpretation,
representation, and usage of information across the report content;

(6)

"semantic data model" means a formal, machine-interpretable representation of
business concepts, their properties, relationships, and constraints, which is derived
from the predefined set of data points that capture the business requirements.

The description of the data points referred to in Article 3 and Article 4 of this Regulation
are provided in Annexes I and II.
Article 3
Format for the reporting of suspicions
1.

5

The format to be used for the reporting of suspicions pursuant to Article 69(1), point
(a) of Regulation (EU) 2024/1624 shall be understood as the following elements
framing the reporting of the required data points:
(a)

their descriptions;

(b)

their dependency on the category of obliged entity and the case reported or on
other related data points;

(c)

their treatment as “mandatory”, “mandatory if available”, “optional”,
“dependent”, or “FIU-required”.

Regulation (EU) No 260/2012 of the European Parliament and of the Council of 14 March 2012 establishing technical and
business requirements for credit transfers and direct debits in euro and amending Regulation (EC) No 924/2009 (OJ L 94, 30.3.2012, pp. 22–
37, ELI: http://data.europa.eu/eli/reg/2012/260/oj).
6
Regulation (EU) 2023/1113 of the European Parliament and of the Council of 31 May 2023 on information accompanying
transfers of funds and certain crypto-assets and amending Directive (EU) 2015/849 (OJ L 150, 9.6.2023, pp. 1–39, ELI:
http://data.europa.eu/eli/reg/2023/1113/oj).

4

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

2.

When reporting suspicions, obliged entities shall report the information requested
in the dataset corresponding to the activity concerned by the suspicion reported
provided in Annex I.

3.

Data points shall be requested by FIUs depending on the activity carried out by the
reporting obliged entity as well as on the type of suspicion being reported on the
basis of the treatment provided in Annex I.

4.

The data points listed in Annex I shall be reported by obliged entities to FIUs either
on a mandatory, mandatory if available, or optional basis.
Data points referred to as “mandatory” shall be required by FIUs and provided by
obliged entities in a systematic manner. Among them, data points referred to as
"technically required” are mandatory data points whose absence shall prevent the
submission of a report of suspicions.
Data points referred to as “mandatory if available” shall be required by FIUs and
provided by obliged entities where the information is available to the obliged entity
at the time of reporting and shall not prevent the submission of a report,
notwithstanding further investigation conducted on the basis of other legal
obligations related to customer due diligence or transaction monitoring or upon
general request from FIUs, and in compliance with Article 73(1) of Regulation (EU)
2024/1624.
Data points referred to as “optional” shall be provided to FIUs on a voluntary basis
where they are considered by obliged entities as relevant to better substantiate the
reported suspicion.

5.

In addition to the treatment mentioned in paragraph 4, data points can be of
dependent and FIU-required nature.
Data points referred to as dependent shall be required by FIUs and provided by
obliged entities only when a specific parent data point or circumstance is present.
Where the relevant condition is met, the treatment to be applied to such datapoints
shall be specified (mandatory, mandatory if available, optional).
Data points referred to as FIU-required may be required by FIUs only if they are
required under national legislation, specific national circumstances or required for
emergency reasons defined by the General Board of AMLA. Obliged entities shall
report them if they are required to by the FIU, which decides the treatment to be
applied. FIUs not applying them may decide not to implement them in their national
reporting systems.

6.

Reports of suspicions shall be transmitted electronically in a machine-readable
format through the reporting platforms of the FIU. In case of emergency or of
impossibility to use the usual reporting channels and file formats, FIUs may accept
a different secure transmission format, in accordance with national regulations.

7.

Obliged entities shall attach any available supporting document to their report of
suspicion in the following situations:
(a)

5

upon request or general instruction from FIUs;

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

(b)
8.

on a spontaneous basis, where they identify that documents in their possession
may be of interest to support the report of suspicion.

AMLA shall provide further detailed semantic data model, which shall be based on
the data set provided in annex I. FIUs shall ensure that their related syntactic rules
are consistent with the semantic model on the basis of a data mapping.
Article 4
Format for providing transaction records

1.

When providing transaction records upon request referred to in Article 69(1), point
(b) of Regulation (EU) 2024/1624, credit institutions and financial institutions
pursuant to Article 2, points (5) and (6), of Regulation (EU) 2024/1624 shall provide
all information corresponding to templates based on the set of data points set out in
Annex II.

2.

Transaction records shall be transmitted electronically in a machine-readable format
specified by FIUs through the reporting platforms of the FIUs or upon request
through the most adequate channel specified by the FIU. In case of duly justified
emergency or of impossibility to use the usual reporting channels and file formats,
FIUs may accept a different secure transmission format, in accordance with national
law.
Article 5
Other characteristics of the dataset

1.

The formats for the reporting of suspicions and for the provision of transaction
records shall be filled in the language used or requested by the FIU to which it is
reported.

2.

The labels of the data points as provided in the templates set out by FIUs shall
correspond to the exact definition and scope provided in this Regulation.
Article 6
Review

1.

Annexes I and II may be reviewed, periodically or in case of emergencies, emerging
trends or adaptation to European or national laws.

2.

This review shall be carried out by a dedicated internal committee set up by AMLA
pursuant to Article 58 of Regulation (EU) 2024/1620, that shall be responsible for
discussing the changes of the annexes before their approval by the General Board
of AMLA in FIU composition and their submission to the European Commission.
Article 7
Data quality

When submitting to FIUs the data referred to in Articles 3 and 4 of this Regulation, obliged
entities shall ensure that such data are complete and address the validation rules verifying

6

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

their technical accuracy, data quality checks ensuring consistency and completeness of the
information reported, and plausibility checks put in place by FIUs.
Article 8
Transitional arrangements
1.

The application of the provisions related to the format for the reporting of suspicions
shall follow a two-phase process.

2.

The first phase shall be of one year following the publication of this Regulation and
carried out as follows:

3.

(c)

FIUs shall carry out an assessment of the completeness and the accuracy of
the Annexes as well as the impact of their implementation in their reporting
platforms, including a gap analysis and a mapping between the Annexes and
their respective datasets, including the treatment applied to data points. This
gap analysis shall follow validation rules decided by the internal committee
referred to in Article 6. It shall form the basis on which AMLA shall, in
cooperation and mutual agreement with FIUs, review the Annexes to this
Regulation with the aim of developing a harmonised reporting format and
seeking for converging the data collection methods where possible. It shall
accommodate national specificities through data points referred to as FIUrequired, but shall limit them to situations where their use or absence would
lead to disproportionate adaptation costs or pose a risk to FIUs’ analysis
capacities.

(d)

The General Board of AMLA shall adopt decisions on that review, including
the addition, removal, merging, or amendment of the data points set out in the
Annexes.

(e)

The General Board of AMLA shall submit the reviewed Annexes to the
European Commission for adoption.

The second phase shall be carried out as follows:
(a)

Within one year following the adoption referred to in paragraph 2, point (c),
FIUs shall develop and publish the requirements of their national reporting
framework and syntactic layer.

(b)

Obliged entities shall be able to submit the required information laid down in
the Annexes within three years following the publication referred to in
paragraph 3, point (a).
Article 9
Entry into force and application

This Regulation shall enter into force on the twentieth day following that of its publication
in the Official Journal of the European Union.
It shall apply from 10 July 2031, with the exception of Article 8, which shall apply from 10
July 2027 and Article 3, which shall apply from 10 July 2032.

7

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

This Regulation shall be binding in its entirety and directly applicable in all Member States.
Done at Brussels,

For the Commission
The President

8

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

Annex I
[see separate document - Report of suspicions pursuant to Article 3 of this
Regulation]

9

FINAL REPORT ON THE DRAFT IMPLEMENTING TECHNICAL STANDARDS SPECIFYING THE FORMAT TO BE
USED FOR THE REPORTING OF SUSPICIONS AND FOR THE PROVISION OF TRANSACTION RECORDS
UNDER ARTICLE 69(3) OF REGULATION (EU) 2024/1624

Annex II
[see separate document – Transaction records pursuant to Article 4 of this
Regulation]

10

3 Accompanying documents
3.1 Impact assessment with cost-benefit analysis
Introduction
As per Article 53(1) of Regulation (EU) 2024/1620, before submitting draft implementing technical
standards (ITS) to the Commission, AMLA shall conduct open public consultations and analyse the
potential related costs and benefits.
This Impact Assessment and Cost-Benefit Analysis (IA/CBA) examines the policy options presented
in the Consultation Paper (CP) on the draft ITS under Article 69(3) of Regulation (EU) 2024/1624.
This assessment is qualitative in nature, with policy considerations mainly relying on expert
judgment from financial intelligence units (FIUs) and AMLA. Quantitative data for this mandate is
currently unavailable, and targeted data collection would impose a disproportionate burden on
FIUs and the private sector without commensurate benefits.
A. Problem identification
Timely and effective reporting of suspicious transactions is critical to detecting financial crime,
combating money laundering (ML), terrorist financing (TF), and preventing criminals from exploiting
the EU financial system. Currently, obliged entities (OEs) report suspicions which could be based on
suspicious transactions (STRs) or suspicious activities (SARs) and transaction records (TRs) based on
templates provided by their national FIUs, leading to inconsistent formats and divergent content
across the EU. The limited harmonisation creates two key challenges: on the one hand, firms
operating cross-border must adapt reporting systems for each jurisdiction, increasing their
compliance costs; and on the other hand, for the FIUs, heterogeneous data and information
requirements hinder effective cross-border cooperation, when FIUs are challenged to process,
analyse, and share information efficiently.
Over the years, the transposition of reporting requirements into national law has led to fragmented
implementation regarding divergence in granularity and data formats. Today, a large number of data
points exist across hundreds of documents in multiple formats, creating operational inefficiencies in
the cooperation between FIUs.
To address these shortcomings, Article 69(3) of Regulation (EU) 2024/1624 requires AMLA to develop
draft ITS to specify the format to be used for the reporting of suspicions by obliged entities, and for the
provision of transaction records.
To note, Article 3(3) of Regulation (EU) 2024/1624 also broadens the scope of obliged entities within
the AML/CFT framework, introducing new categories that were not previously subject to AML/CFT
requirements, including the reporting on suspicions. The new categories include crowdfunding service
providers, investment migration operators, football clubs and agents, credit intermediaries for
mortgage and consumer credits, non-financial mixed activity holding companies, as well as types of
crypto-asset service providers and traders in certain high-value goods, the latter of which were
considered obliged entities under the previous framework within narrower aspects of their business
activities. Moreover, Article 3(2) of Directive (EU) 2024/1640 empowers Member States to apply all or
part of Regulation (EU) 2024/1624 to other entities identified as exposed to money laundering and
terrorist financing risks. By expanding the list of obliged entities, the Regulation seeks to address
emerging ML/FT risks in the financial and non-financial sectors by ensuring that gatekeepers to the
financial system are able to detect AML/CFT risk in the internal market.
The draft ITS developed by AMLA ensure that all obliged entities, encompassing the financial and nonfinancial sector, apply, consistent reporting formats.
B. Policy objectives
The overarching objective of this mandate is to establish a standardised, EU-wide reporting framework
regarding the reporting of suspicions and the provision of transaction records. It aims to a) harmonise
the information exchange between FIUs and obliged entities across the EU; b) clarify and standardise
reporting requirement for all obliged entities in the EU while reducing compliance cost as much as

11

possible; c) enhance FIU efficiency in processing reported suspicions as well as TRs and improve
cross border cooperation.
C. Baseline scenario
Under the baseline scenario, obliged entities would report suspicions as set out in Chapter V of
Regulation (EU) 2024/1624. While this Regulation already implies a certain level of harmonisation in
respect of reporting suspicions, format needs to be specified to ensure a harmonised, consistent and
effective reporting of suspicions across the EU.
The limited harmonisation in the description of data points may give rise to continuous divergence in
the scope and format of information exchanged and thus continue to pose a compliance burden on
obliged entities operating across borders, as well as continue to hinder effective cooperation between
FIUs.
For example, an obliged entity operating in multiple Member States must maintain separate reporting
structures to reflect different templates and their respective interpretation, leading to increased
compliance costs; FIUs receiving reports on suspicions with varying levels of information and details
face higher processing times, leading to delayed risk assessments for obliged entities. For obliged
entities in the non-financial sector, unclear terminology, often shaped by data requirements; in the
financial sector, may lead to underreporting of suspicions as a result of ambiguous requirements.
In the absence of binding technical specifications, obliged entities would continue using national
templates, perpetuating asymmetry in data exchange and hindering effective ML/TF detection.
D. Options considered, impact assessment, and preferred option
This section outlines the main policy options considered during the development of the draft ITS under
Article 69(3) of Regulation (EU) 2024/1624, evaluating their potential costs and benefits before
identifying the preferred approach.
Overarching principles
Overall, in line with the objectives of the AML/CFT framework, this draft ITS contains standardised
provisions aimed at enhancing harmonisation and improving the clarity and consistency of the
information and data needed for reporting suspicions by the obliged entities. This strengthens
cooperation and ensures administrative efficiency, thus facilitating FIUs’ analyses and subsequent
follow-up.
The policy decisions adhere to the principle of proportionality. The draft ITS aims to define obligations
that are suitable and necessary to achieve the desired outcomes, and do not impose additional
burden on the obliged entities that is excessive in relation to the objective pursued.
Moreover, AMLA strives to be comprehensive and unbiased, by considering the material impact of this
regulatory instrument on all obliged entities within the financial and non-financial sectors, giving equal
importance to the interests and needs of the obliged entities that are impacted at the same level
including entities which were not subject to AML/CFT requirements under the previous framework, as
well as different operational capacities of FIUs.
AMLA aims at ensuring continuity by taking into account and building on work and stakeholder
consultations already undertaken by the Council of Europe Technical Support Instrument (TSI)
project7. This project aimed at improving the efficiency of FIUs’ analytical capacity in the processing of
suspicious transaction reports (STRs) and transaction records (TRs) through a mapping of existing
data points and the development of a ‘Standardised Minimum Data Set’ containing the most common
data points used across EU FIUs and introducing a common description for specific terms and a
proposed format in which they should be reported to the FIUs as well as the inter-relationship between
them.
The principle of technological neutrality was also respected in relation to the feasibility of accessing,
collecting and reporting the requested information and data by the financial and non-financial sector.
Scope

7

To contribute to elaborating this ITS, several FIUs submitted a request and obtained assistance from a TSI project co-implemented by the
Commission (DG Reform) and the Council of Europe. The project was launched in May 2025 and has delivered most of its outputs, which are a
mapping of all data points required across EU/EEA Member States, and a core set of common data, as well as proposed data types.

Under the draft ITS, the aspect of technical implementation was excluded, as the reporting platforms
and analysis platforms of FIUs differ from country to country; hence this aspect will be excluded from
the cost and benefit analysis.
Policy issue 1: Fully or partially harmonised reporting format
Article 69(3) of Regulation (EU) 2024/1624 requires AMLA to standardise the reporting formats obliged
entities use for reporting suspicions and for the provision of transaction records. In this regard it is
particularly important for the reporting of suspicions to determine the level of harmonisation for the
structure and technical specifications of data reported, as well as the technical format to be used.
Based on the initial analytical work undertaken by the Commission and the Council of Europe’s TSI
project, existing reporting formats vary greatly in terms of scope, granularity and format, due to the
underlying country-specific needs and requirements. To balance the objective of convergence with the
need for proportionality and operational feasibility, the degree of harmonisation needs to be carefully
assessed varying from the inclusion of country-specific data to the full harmonization with no room for
country specificities. In this regard, the following options were considered:
• Option A: Harmonised core data set with limited additional Member States’ data
requirements;
• Option B: A fully harmonised data set applicable across all Member States.
Under Option A, the draft ITS would establish a core set of common data points, mandatory for all
obliged entities in any jurisdictions while simultaneously complemented with limited country-specific
data points essential for analysis by each respective FIU. This option combines common data points,
with limited country-specific additions to accommodate different operational realities of FIUs.
Additionally, this option provides FIUs with the flexibility how to implement the technical
specifications into their national reporting systems.
Benefit:
This option would offer sufficient flexibility for FIUs to tailor the list of data points to their country
needs allowing to continue their internal analysis procedures and structures, by maintaining the
scope of information gathered for each reported suspicion.
It would provide a more efficient solution for FIUs, by limiting possible adaptation cost when amending
internal processes and procedures. This approach would further recognise the historic development
and learning process of the FIU to arrive at the current set of data points, which often is the result of an
iterative process and joint effort between the FIU and the obliged entities.
Cost:
However, allowing country specific additions would maintain the compliance costs for obliged entities
operating cross-border, where country specificities continue to require individual reporting structures
and procedures per jurisdiction.
Further, country-specific additions, even though essential for the individual FIU, would continue to
pose interpretation and operational applicability challenges for cooperating FIUs.
Finally, this option would reduce the level of harmonisation and partially limit the efficiency gains,
particular regarding cross-border cooperation and analysis, achievable through fully harmonised
reporting standards.
Under Option B, a uniform set of data points would apply across all EU Member States, and no
optional country-specific additions would be permissible. Therefore, to maintain and safeguard the
FIUs individual capacity to effectively scrutinise suspicions received, indispensable country-specific
data fields would need to be incorporated into the common set of data points, thereby expanding its
scope. Under this option, obliged entities would submit an identical reporting format, regardless of
their geographic location. Option B would need to strike a careful balance between identifying and
including only the most critical national data requirements, while keeping the overall data set concise
and manageable.
Benefit:

This option would maximise the formal consistency and convergence across jurisdictions. It would
simplify the regulatory framework and provide greater legal clarity by mandating obliged entities
irrespective of their geographic footprint to work with one common structure.
This option would reduce the complexity associated with developing and maintaining multiple
country-specific data point lists and in turn facilitate communication, implementation and the
development of common guidance. It may therefore be seen as advantageous from the perspective of
administrative simplicity and long-term maintenance of the framework.
In addition, one standardised list of data points could significantly reduce the recurrent compliance
cost of those obliged entities operating cross-border as centralised adjustments and reporting
structures could be applied.
Finally, it is expected to facilitate the cross-border information exchange between FIUs as the
standardised set of data points would avoid current challenges in interpretation and eliminates
ambiguity.
Cost:
A fully harmonised list would imply that essential national data fields will be incorporate into the core
data set, resulting in a more extensive standardised list of data points. The scope of these data
requirements would be directly linked to the compliance burden on the private sector, particular for
non-financial obliged entities and smaller businesses. Currently the submission of suspicions varies
significantly across sectors, with the non-financial sector reporting considerably less suspicions.
Expanding the scope of data fields to be reported, would further compound compliance challenges for
the non-financial sector and increase the reporting burden for smaller obliged entities potentially
disregarding their limited reporting capabilities.
In addition, this option would impose a higher implementation and maintenance costs at the level of
the individual FIUs, as a lengthy reporting template, including data points not relevant to the national
context would need to be explained, maintained and updated.
Moreover, the omission of data points, which used to be readily available under national specificities,
would generate loopholes in the information collected, resulting in difficulties for FIUs’ to efficiently
analyse suspicions.
Preferred option
Option A was selected as the preferred option. It ensures a sufficient level of harmonisation, while
providing for a certain degree of flexibility by allowing FIUs to adapt, with limitations, the reporting
formats to national specificities. To mitigate the risk of continued fragmentation, this approach retains
a common core set of data points appliable across all jurisdictions. While accepting partial
constraints on harmonisation, this option emphasises efficiency gains in analysing suspicions at
country level due to the full availability country-specific data, ensuring practical usability for FIUs.
Further, this option could be considered as the foundation for standardisation, upon which further
harmonisation efforts will be built. Currently, FIU national reporting systems are characterised by
differences in structure, scope, granularity and format. This heterogeneity reflects the range of
adaptation challenges, when implementing a unified reporting format. In this context, a phased
development of the harmonised datasets for the reporting of suspicions was considered. This
approach was assessed to be justified in light of balancing operational feasibility with the overall
convergence objective.
Therefore, a standardised set of data points with limited country-specific additions and the flexibility
how to implement them into the national reporting systems, supports a nuanced and balanced
approach. It constitutes a foundation for harmonisation to proceed in a gradual way, without imposing
disruptive changes particular to the FIU internal functioning. Moreover, the additions and changes
would be collectively decided by FIUs under a structured process coordinated by AMLA, to allow for
predictability and consistency of changes for obliged entities.
To note, based on Article 87 of Regulation (EU) 2024/1624, the Commission will assess, by July 2032,
the obstacles and opportunities to establish a single reporting system at Union level for reporting of
suspicions, where further harmonisation particular regarding file format could be considered.

Policy issue 2: The same format for all obliged entities or needs-based adaptions, specifically
for the non-financial sector
Currently, obliged entities from the Financial Sector (covering diverse business activities, such as
payment institutions, currency exchange office, insurance undertakings, credit institutions, etc.), are
issuing most of the reports of suspicions (estimated to be around 90% of all reports).
However, since the new regulations, and with ongoing harmonisation efforts, the volume of
contributions from the non-financial sector (NFS) is expected to increase.
The non-financial sector as defined under Article 3(3) of Regulation (EU) 2024/1624, comprises
diverse categories of obliged entities, each differing in size, business models, and national sectorial
legislation across Member States. In addition, the level of AML/CFT maturity differs depending on the
inclusion into the AML/CFT regulatory package. This heterogeneity adds complexity to AMLA’s
harmonization efforts, carefully balancing sector specificities with ensuring a cohesive EU-wide
approach. Therefore, consideration has to be given to the option of developing different datasets for
the two sectors.
• Option A: a single standardised dataset for the financial and non-financial sector.
• Option B: a different but standardised dataset adapted for the overall non-financial sector
• Option C: a set of common datapoints for the non-financial sector complemented with
additional data points per sector category where needed, and the same logic for the financial
sector when providing transaction records.
Under Option A, the dataset for all obliged entities regardless of their business model, size, nature or
business sector, would be the same. A full harmonisation of the dataset will need to be sufficiently
comprehensive to accommodate all sector specificities of the financial and non-financial sector,
covering different terminology and business activities to be applicable to all obliged entities.
Benefit:
This option would prioritise the overall objective of harmonisation and consistency across the EU.
A standardised common dataset for all obliged entities of the financial and non-financial sector,
would support the maintenance and administration of the template; aggregation and statistical
analysis would be enhanced. In addition, a common dataset would reduce administrative costs for
entities operation across multiple sectors and thus facilitate their reporting obligation.
Costs:
Full harmonisation of the dataset to accommodate both sectors’ specificities would insufficiently
account for the structural differences between the non-financial sector and financial sector, unless it
reflects all differences in a single template which would inevitably lead to challenges in managing
such a large dataset. For example, detailed information on accounts and transactions would often not
be available to obliged entities in the non-financial sector; while other data points are inherently
sector specific, such as ‘amount spent’, ‘amount gained’ or ‘amount lost’ being relevant only to the
gambling sector. As noted above, an extensive common data set would be counterproductive to
promoting reporting compliance among obliged entities, particularly those with limited reporting
capacity that would rely on a simple and easy way to report suspicions.
Further, in the process of consolidation, there would be the risk to impose data points designed
around the relative data availability of the financial sector to the non-financial sector characterised by
a much more diverse population.
Under Option B, AMLA would develop two separate datasets for reporting suspicions, one tailored to
the financial sector and another tailored to the non-financial sector to better account for their distinct
operational characteristics with no explicit focus on sub-sectors. This approach allows to focus on the
appropriate terminology to reflect the respective business models. However, the development of one
uniform standard dataset applicable to the diverse non-financial sector, encompassing sectors such
as lawyers, traders in high-value goods or football clubs, would necessitate a significant extension of
the core data set to accommodate varying business models and reporting requirements.
Benefit:

A reporting template tailored to the specificities of the non-financial sector would support the
reporting compliance, particularly as this sector has historically submitted fewer suspicions, partly
due to financial sector centric requirements and terminology. By aligning the requirements and
terminology of the template to the realities of the non-financial sector, this approach would address
one element amongst others (e.g. awareness, reporting capacity, etc.), which is likely to accelerate
information exchange and increase suspicion reporting by the non-financial sector.
Additionally, it would reduce the reporting burden on obliged entities operating across multiple nonfinancial sub-sectors, such as lawyers, notaries and trust & company service providers, accountants,
and auditors, by providing a standardised reporting format applicable to all.
Finally, by developing a distinct and more suitable dataset for the non-financial sector, AMLA would
emphasise and reinforce the non-financial sector role in combating money laundering and financing
of terrorism.
Costs:
At the same time, a fully harmonised dataset for the non-financial sector would still not sufficiently
reflect the diversity of the sector. Given the differences in business models and sector-specific
activities, some data points would likely be less meaningful or less informative in certain sub-sectors,
while others might not be adequately captured.
On the side of the FIUs, maintaining, updating and communicating on separate reporting formats
would further increase internal administration costs. Maintaining two distinct reporting formats
inevitably embeds the differences in reporting suspicions and manifests divergence.
Under Option C, AMLA would develop a separate dataset for the reporting of suspicions for the nonfinancial sector and further refine it with sub-sector-specificities where needed. This policy
consideration is based on the acknowledgment of the diverse non-financial sector characteristics.
Based on this understanding, AMLA would consider adding sector specific data points to a common
general applicable reporting dataset to ensure relevance across various sub-sectors. As for
transaction records, AMLA would develop separate datasets adapted to the different activities of the
financial sector.
Benefits:
Given the size and the heterogeneity of obliged entities, coupled with the predominance of micro
enterprises in the non-financial sector, targeted business-model-specific terminology where needed,
(for example ‘service & product provided’ versus ‘transaction performed’), would simplify reporting
compliance and adhere to the principle of proportionality, particularly for small businesses. Thus, the
need-based sector-specific additions are expected to encourage and increase voluntary reporting of
suspicions.
In addition, maintaining country-specific data points would improve the accuracy with which the
reported information reflects the actual context, leading to more efficient analyses.
Focusing on precise and sector-specific terminology, would increase legal clarity and consistency
while reducing ambiguity.
Costs:
This approach would compound the administrative burden for FIUs. They would need to manage not
only separate templates for the financial and non-financial sector, but also where necessary, sector
specific subcategories within the reporting format, adding another layer of complexity. As a result,
national FIUs would face transaction costs in terms of managing and updating divers and lengthy
reporting formats.
In addition, this approach would limit the level of harmonisation across sectors.
Preferred option
Option C was selected as the preferred option.
While option A aligns with the principle of full harmonisation and standardisation it imposes a
disproportionate reporting burden on the non-financial sector, primarily due to the expected large data
set and finance-centric terminology. Although Option B acknowledges the differences between the
financial and non-financial sector, consolidating various distinct sub-sector categories into a single
reporting template would still not adequately reflect the sector-specific requirements. As such it

would not sufficiently address proportionality or address the compliance burden for the non-financial
sector. After careful consideration, Option C emerged as the preferred solution, as it best supports
AMLA’s wider policy objective of ensuring proportionality, simplification and reduced barriers for small
businesses. While this approach achieves a lower degree of harmonisation, it is justified by its
expected increase in reporting accuracy, resulting in improved analyses, as well as expected
enhanced reporting compliance by the non-financial sector based on a more relevant and tailored
data set. To maximise consistency where possible, the data points are designed and defined to cover
comparable scenarios across different obliged entities in the non-financial sector. In addition, further
simplification is applied to the non-financial sector, through the declaration of “mandatory if available”
or “optional” data - required only if the information is available to the obliged entity or deemed relevant
by it. Moreover, the non-financial sector dataset encompasses fewer data points, specific guidance
and additional options on how to provide information. Where necessary, data points will be further
clarified with specific description to provide legal clarity.
Further assessment
The public consultation provided additional quantitative and qualitative insights for the presented
policy options and expected compliance costs of the draft ITS. Although the feedback is not
representative of the population of obliged entities, it provides useful indication regarding the expected
impact of the draft ITS, thus complementing the qualitative assessment underlying the initial IA/CBA
and allowing the preferred policy options to be tested against stakeholders’ experience.
A general overview of responses received is provided in Chapter 4.2.
The assessment below considers the public consultation responses to the policy options initially
discussed.
Caveat: The consultation results are not representative of the sectors concerned, they provide only
directional insights and should not be regarded as statistically representative: The number and
composition of respondents varied across questions and sectors, and the respondent population for
the quantitative questions was relatively limited – 109 distinct responses (ref. Chapter 5.3). For some
questions, fewer than 100 respondents provided an answer. Given the breadth and diversity of the
population of obliged entities covered by the draft ITS, the results should therefore not be regarded as
statistically representative.
Nevertheless, taken together with the qualitative comments, the results provide useful indications of
the nature and scale of the expected impacts and help assess whether the assumptions underlying
the preferred options remain appropriate.
Regarding policy issue 1 “Fully or partially harmonised reporting format”
The impact assessment discussed:
• Option A: harmonised core dataset with limited additional Member States’ data
requirements; and
• Option B: A fully harmonised dataset applicable across all Member States.
Considering the various costs and benefits, option A was the preferred option.
The consultation responses broadly support the analysis of associated costs and benefits: Although
only 20% of respondents expressed explicit support for the inclusion of country-specific data points,
the remaining 80% primarily raise practical challenges rather than opposing the concept itself. The
explanatory comments suggest that respondents generally accept the need for a limited number of
national data requirements, provided that these are legally justified, proportionate, and confined to the
minimum necessary to meet national obligations.
The main concerns relate to fragmentation of reporting templates which could lead again to nationalspecific formats, posing particular challenges for cross-border reporting. Other concerns relate to
data protection issues. Respondents suggest addressing these concerns by reviewing and reducing
the scope and granularity of data points, centralizing the governance and repository of data points
(e.g. at AMLA), providing clear and operational guidance, and introducing regular reviews to support
greater convergence and harmonization over time. This aligns with Article 87 of Regulation (EU)

2024/1624, which requires the Commission, from July 2032 onwards, to assess the obstacles and
opportunities to establish a single Union-level reporting system for reporting of suspicions.
Regarding policy issue 2 “The same format for all obliged entities or needs-based adaptions,
specifically for the non-financial sector”
The impact assessment discussed:
• Option A: a single standardised template for the financial and non-financial sector;
• Option B: a different but standardised template adapted for the overall non-financial
sector; and
• Option C: a set of common datapoints for the non-financial sector complemented with
additional data points per sector category where needed, and the same logic for the financial
sector when providing transaction records.
Considering the various costs and benefits, Option C was the preferred option.
The consultation responses suggest support for sector-specific data points in principle. 53.5% of
respondents agreed with the proposed grouping of obliged entities for the purpose of differentiated
reporting templates and 46.5% disagreed. Stakeholder views did not differ materially between the
financial and non-financial sectors. Importantly, the qualitative feedback indicates that the level of
opposition to the principle may be overstated. Most concerns were generally not directed at the
concept of sector-specific data-points itself, but rather to the perceived lack of granularity and
suitability of the proposed data points in reflecting the diverse characteristics of individual sectors and
sub-sectors.
Therefore, most responses support sector-specific differentiations per templates, and welcome the
split between financial and non-financial sectors. However, they raise concern that the proposed
datasets are not yet sufficiently sector-specific and request clear guidance which dataset is
applicable to which (sub)sector, particularly for entities operating across sectors.
Feedback on compliance costs of implementing the draft ITS
The public consultation provided useful insights on the anticipated compliance costs by obliged
entities.
Regarding one-off investment costs associated with adopting reporting systems to the requirements
of the draft ITS, views are broadly balanced: While 52% expect a disruptive impact, 48% view these
costs as manageable, limit or non-tangible. However, views differ across sectors. Non-financial
respondents expressed greater concern, with 68% anticipating disruptive one-off implementation
cost, compared with 47% of respondents from the financial sector.
The qualitative feedback suggests that cost perceptions are driven primarily by the degree of
operational and technological change required. Respondents who expect disruptive costs mostly refer
to changes to the reporting and case-management system and interfaces, the mapping of internal
data to new data points, revisions to procedures, policies and controls, as well as testing and staff
training. Smaller professional firms refer more to staff time, training and possible external compliance
or IT help, reflecting their more limited internal resources. Across respondents group, the anticipated
investment costs are closely linked to the volume and granularity of required data points and thus
impact small firms with low reporting volume more.
With regard to recurrent compliance costs, the vast majority of respondents (85%) anticipate an
increase in reporting related expenditure, with the most frequent selected cost band in the range of 2130% (15 respondents). At the same time, a significant part, 19% (11 respondents) expect the recurrent
costs to more than double. By contrast, only 12% anticipate no impact, and only 3% anticipate a
reduction in costs (3%); respondents generally anticipate a considerable and sustained rise in
compliance costs.
The underlying justification for the increase in recurrent costs are largely driven by the volume and
granularity of data points, increasing the time and effort spent on each report, particular in deciding
the validation rules for each data point.
Overall, the introduction of the draft ITS is perceived to produce certain one-off investment costs
linked to an increase in recurrent cost most frequently assessed to fall within a 11-30% cost band.

Concluding: The consultation feedback broadly supports the preferred policy options identified in the
impact assessment for both policy issues, while highlighting implementation challenges that warrant
further refinement of the draft ITS.
For Policy Issue 1 (fully or partially harmonised reporting format), the feedback generally validates the
preference for Option A, namely a harmonised core dataset complemented by a limited number of
justified national data requirements. Although only a minority of respondents explicitly endorsed
country-specific data points, the qualitative feedback suggests that stakeholders do not
fundamentally oppose limited national requirements where these are necessary, proportionate and
legally justified. Concerns are primarily directed at the risk of reintroducing fragmentation through
divergent national reporting requirements, rather than at the principle itself. Overall, the consultation
supports maintaining limited national flexibility, provided that strong governance, clear guidance and
regular reviews are implemented to safeguard harmonisation and facilitate future convergence
towards a more integrated Union-wide reporting framework.
For Policy Issue 2 (common versus sector-specific reporting datasets), the consultation feedback also
supports the direction of the preferred Option C, which combines common data points with sectorspecific requirements where appropriate. While responses on the proposed grouping of obliged
entities were mixed, qualitative comments indicate that reservations largely reflect concerns about
the current design and granularity of the datasets rather than opposition to sector-specific data points
and templates. Stakeholders broadly recognise the need for differentiated reporting requirements
between financial and non-financial sectors and support further tailoring to reflect the characteristics
of individual sectors and sub-sectors. The feedback therefore confirms the rationale for a
differentiated approach, while highlighting the need for greater sector specificity and clearer guidance
on datasets applicability.
Taken together, the consultation results provide no evidence that would call into question the
preferred policy options identified in the impact assessment. Rather, they broadly confirm the
underlying policy choices, while emphasising the importance of proportionality, clear implementation
guidance, harmonised governance arrangements and continued refinement of data requirements to
minimise the stated compliance costs and maximise reporting effectiveness.

3.2 Feedback on the public consultation
3.2.1 GENERAL INFORMATION
AMLA publicly consulted on the draft proposal contained in this paper. The consultation period lasted
for 11 weeks and ended on 20/09/2026. This paper presents a summary of the key points and other
comments arising from the consultation, the analysis and discussion triggered by these comments
and the actions taken to address them if deemed necessary.
Method applied: A total of 139 submissions were received from stakeholders across all 27 member
states, including 22 respondents from ‘other’ regions8. Of these submissions, 37 submissions were
substantially ‘identical’ and were consolidated into 7 response groups. The analysis therefore reflects
1099 distinct responses. Percentages indicated are based on the number of responses for each
question, excluding responses which did not provide any answer to the respective question.
While the geographic coverage was broad, the overall number of participation remained limited.
Consequently, the results should not be interpreted as representative of the entire population of
obliged entities in the EU. Rather, the results provide directional insights and should be regarded as
anecdotal evidence. Therefore, findings should be interpreted as stakeholder feedback rather than as
a statistically representative survey.
8

Origin of 22 respondents indicating "other": EU/EU associations (13), Norway (2), UK (3); no response (2), Pakistan (1), and United Arab Emirates (1).

9

139 submissions result in: 102 distinct submissions + 7 combined responses = 109 distinct responses.

Figure 1. Geographic distribution of response

Not reflected on the map: Texts specified under ‘Other‘ (22 respondents, 22 different).
Source: AMLA’s own analysis
Participation from the financial sector (54%) and non-financial sector (42%) was fairly balanced.
Within the financial sector, most contributions stemmed from credit institutions or branches, followed
by investment firms and insurance undertakings. Non-Financial Sector responses originated from
about 15 different sectors led by auditors, gambling services, legal professionals and external
accountants. To note, respondents could select multiple answers regarding their sector affiliation.
Figure 2. Participation by sector

Sour

ce: AMLA’s own analysis (n=109 responses, multiple selections possible)
Regarding the overall approach taken to develop the draft ITS 69.3, responses were supportive: 62%
fully or to some extent supported the approach, while 38% disagreed fully or to some extent. As such,
the consultation results suggest general support for the approach among respondents.
3.2.2

SUMMARY OF KEY ISSUES AND AMLA’S RESPONSE

Figure 3. Response to approach taken

Source: AMLA’s own analysis (n=101 responses)
One-off and ongoing costs:
Feedback received:
A notable outcome of the consultation is the assessment of one-off investment costs. Contrary to
concerns that the introduction of the ITS 69.3 would predominantly be dismissed as disruptive, only
half of the respondents supported this view (52%). The other respondents generally viewed the one-off
implementation costs as manageable (36%), limited (7%) or non-material (4%).
Figure 4. Assessment of one-off investment costs

Source: AMLA’s own analysis (n=94 responses)
However, a noticeable divergence emerges between sectors. While the financial sector respondents
are split in their assessment of one-off investment costs: with 44% considering the costs as disruptive
and 56% viewing them as manageable, limited or marginal. By comparison, responses from the nonfinancial sector express greater concern: 62.5% classify the costs as disruptive against 37.5% who
consider the costs as manageable or limited. However, responses from some respondents suggested
a misunderstanding regarding the reporting arrangements, with some of them assuming that OEs
would be required to develop their own reporting system, whereas the reporting platforms will remain
the same and continue to be provided by FIUs.
A significant challenge identified by respondents relates to ongoing recurrent costs. Approximately
85% of respondents anticipated an increase in the recurrent costs associated with the introduction of
the draft ITS 69.3.

Figure 5. Assessment of ongoing recurrent costs

So
urce: AMLA’s own analysis (n=96 responses)
Among the respondents who expected an increase in recurrent costs and provided further details (58
responses), the most frequently cited cost increase (15 responses) was 21-30%. Notably, a significant
part (11 responses) anticipates the recurrent costs to more than double, exceeding a 100% increase.
Stakeholders identified the primary cost drivers as follows (multiple selections were possible):
• Changes in reporting format complexity (76%)
• IT system adaptation requirements (76%)
• Volume of required data fields (74%), and
• Staff training and procedural changes (72%).
Figure 6. Identified cost-drivers

So
urce: AMLA’s own analysis (n=92 responses, multiple selections possible)
To note, the main cost-drivers differ between the financial and non-financial sector: while the financial
sector’s primary concern lies with the adoption of IT systems followed by format complexity and staff
training & procedure, next to data volume; The main cost drivers for the non-financial sector are led by
the volume of data points, followed by the format complexity, next to training & procedures.
In the narrative, respondents frequently linked higher costs to the volume and granularity of required
data. Many requested that reporting requirements be limited to data points that are clearly necessary,
proportionate and supported by a legal basis. National divergence in data points including their
language, perpetuate cost drivers. In addition, a disproportionate reporting burden for micro and small
entities was highlighted.
The concerns regarding costs are reflected in the respondents’ assessment of the implementation
timeline. The largest group of respondents (41%) estimate that full adaptation to the new reporting
framework would require 2-3 years, supported by further 28%, who anticipate that implementation
would take more than three years. This suggests that, while initial investment costs may be
manageable, the operational and organizational adjustments required to embed this framework are
expected to be substantial and long-lasting.

Figure 7. Expected implementation timeframe

Source: AMLA’s own analysis (n=92 responses)
AMLA’s response:
While part of these costs is inevitable, AMLA clarified that the reporting platforms will continue being
provided by FIUs, so the technical implementation costs should be minimal for obliged entities
reporting only a few times per year. Additionally, the working group reduced as far as possible without
lowering data quality and FIU analysis capacities, the scope of OEs concerned by a specific data
point, as well as the related treatment.
Clarification and guidance:
Feedback received:
One topic elicited a particularly clear response from stakeholders (n=105 responses): the need for
greater clarification and guidance. A clear majority (94%) requested further clarification of the ITS
requirements including precise definitions and executable rules for key terms such as ‘available’,
‘missing information’.
AMLA’s response:
AMLA introduced further clarification and details in the guidance and sometimes in the ITS, where it
was relevant and possible. However, some of the comments raised were beyond the scope of the ITS,
and could not be addressed in this context. AMLA will assess the best way of addressing those
questions in a different way, where possible.
Tailored datasets depending on categories of OEs and cases reported:
Feedback received:
A more divided response (n=99 responses) concerned the grouping of obliged entities for the purpose
of reporting templates. While a small majority preferred the grouping of obliged entities (53.5%), the
other half (46.5%) opposed the grouping. A similar mix of responses were observed between the
financial and non-financial sector. However, the main criticism referred to the grouping not being
sufficiently granular.
AMLA’s response:
Following the consultation feedback and further discussion with the working group, the draft ITS now
presents annexes in a simplified way but with enhanced level of granularity, that will be further
developed through FIUs’ mapping:
• Annex I now contains 4 different datasets, one general for the financial and credit institutions,
one specific for CASPs, one general for the non-financial sector and one specific for the
gambling sector. This simplification was based on the observation that among the initial 9
datasets, most of them were almost similar, and their main differences were related to
attributes/values and guidance.
• Wherever it was possible, AMLA clarified and detailed the guidance based on the requests and
questions from the respondents to the public consultation.
• Annex II provides the same four datasets as presented in the consultation paper, but guidance
will clarify the dataset to be used depending on the activity of reporting obliged entities.

Further assessment carried out during phase 1 (pursuant to Article 8 of the ITS) may lead to
the development of additional sector-specific datasets.
Additionally, the adaptation to the case reported is introduced by the dependency rules provided in
the annexes, and further explained in the guidance.
Country-specific data points and level of harmonisation:
Feedback received:
Four in five respondents (80%, n=93 responses) state challenges (not rejection) posed by
incorporating country-specific data points but mostly accept that national legal frameworks justify
some additional data points, which should be exceptional and limited. The main concern refers to
fragmentation and the need to maintain jurisdiction-specific formats for anyone reporting crossborder. Responses call for strict adherence to analytical needs, a centrally coordinated register and
governance for all fields, and a periodic review to improve convergence.
AMLA’s response:
To address these concerns, AMLA developed the guidance where relevant, and will include FIUrequired data points in its centralised governance of the datasets – under a process that is still under
construction but will most likely be included. Once the mapping will have been performed, the
guidance will indicate, for each FIU-required data point, the Member States in which it is required, as
well as its respective treatments, attributes and values. Moreover, one of the objectives of the periodic
review is precisely to enhance the level of convergence over time.
Overall, the consultation indicates no objection to the design of the draft ITS 69.3; however,
respondents expressed concern, that the proposed degree of national flexibility could weaken the
objective of harmonisation.
Stakeholders expect recurring compliance costs to increase, driven primarily by the volume and
granularity of required data fields, reporting complexity, IT adaptions and staff training requirements.
These factors are also reflected in a request for an extended implementation period beyond two years.
Among key recommendations, respondents highlighted the need to reduce the number of (country
specific) data points and to focus on justifiable and proportionate data points. They further called for
more precise, unambiguous and executable guidance for the reporting templates, as well as
additional more sector specific data points and templates. Such refinements are expected to support
effective and consistent implementation.
The feedback on the public consultation provides useful insights to further validate the policy
assumption and choices made. Changes to the draft ITS have been incorporated as a result of the
responses received during the public consultation.
