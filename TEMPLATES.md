# Templates

This document is a child Markdown file for ``SKILL.md``. The current version is "1.0.0+20261211.230000.000000000". 

The executing AI agent should check whether the academic venue is in the academic journals and conferences listed below in order of priority. 
If it is, go to the corresponding guideline. 
If it is not, check whether the academic publisher is in the academic publishers listed below. 
If it is, go to the corresponding guideline. 
Otherwise, return ``null`` to ``SKILL.md``. 

- Academic journals
  - Engineering Applications of Artificial Intelligence (EAAI)
- Academic conferences
- Academic publishers
  - Frontiers

The current version is "3.2.0+20261211.230000.000000000". 

## A. Academic journals

### Engineering Applications of Artificial Intelligence (EAAI)

Initialize the string with the following value in the fence code block. 

```text
REFEREE REPORT FORM (Strictly Confidential)

Please mark the appropriate space by typing an 'X' or N/A (not appropriate).

1. Scope
__Of general relevance
__Very relevant in the field of.......................
__Very specialized

2. Information contained
__New techniques/theory
__New application of known concepts
__Valuable confirmation of known techniques
__Repetition of known material
__Too theoretical

3. Conclusions drawn
__Adequate
__Not justified
__Suffer from major omissions
__Suffer from loose generalizations

4. Title
__Adequately descriptive
__Should be changed

5. Abstract
__Clear and adequate
__Should be rewritten
__Missing

6. Language
__Grammatically good
__Needs revision

7. Presentation and style
__Adequate
__Too brief for clarity
__Too comprehensive, must be shortened
__Contains irrelevant material
__Arrangement unsuitable; Could be better subdivided

8. Illustrations
__Number and quality adequate
__Fig(s) ...... may be omitted
__A figure is desirable to illustrate
..................................................
__Quality of prints/drawings inadequate

9 Tables
__Adequate
__Should be rearranged to represent data more clearly
__Table ...... may be omitted

10 Abbreviations, formulae, units
__Conform to acceptable norms
__Do not conform to accepted standards; should be changed
__Should be explained

11 Literature references
__Adequate
__Inadequate
__.................. cannot be located

12 The paper is graded as
__Excellent
__Good
__Acceptable
__Sound, but dull
__Confirmatory
__Without obvious significance
__Weak
__Too speculative
__Too preliminary
__Outside this journal's scope

**********************************

Please enter here any further information that is necessary before a decision can be made: 

The below checklist covers the points made in the above review form, as well as other aspects which would need to be considered when making your assessment.

1. Scope
Is there an immediate "appeal" to a practicing industrial engineer? 
Is the title explicit, attractive, and interesting? 
Is the abstract clear and to the point, stressing both the specific application and the generic aspects of the work? 

2.
Does the Introduction clearly state the application area? 

3.
Is there real evidence of the practical industrial benefits of the technologies/methodologies introduced (e.g., where it was applied, and what improvements resulted)? 
Does the Conclusion state these clearly? 

4.
Are there generic aspects that make the work applicable beyond a narrow range of applications? 
Are these clearly brought out in the paper? 

5.
Is the paper correct technically? 

6.
Is there some aspect, either in theory or application, which is new or innovative? 

7.
Is the paper intelligible, but non-trivial, to a practicing professional engineer in the field of intended application? 

8. Is the paper intelligible, and of some relevance, to practicing professional engineers in other fields? 

9.
Is the paper easy to read, i.e
* Is it to the point? 
* Is it grammatically and semantically simple and correct? 
* Are the figures, graphs, etc., clear, explicit, and properly labeled? 
* Are the mathematics essential? (Enough detail should be given so that numerical examples can be reproduced exactly, but mathematical proofs should be referenced, rather than spelled out in tedious detail.) 
* Are the references complete, and relatively easy to obtain? 
* Is the length appropriate? (Most papers will tend to be between 5 and 8 pages in length, but shorter or longer papers are acceptable if their lengths are appropriate to their contents.) 

10.
Survey/review papers should be authoritative and of high quality. 

11.
Finally,
Would the paper justify the time spent by a busy person in reading it? 
Did you, the reviewer, learn something from it? 
```

Before ``**********************************``, answer each question by replacing the ``__`` before the correct option with ``X `` according to the comment list. 
Ensure that there is a space character after the letter ``X``. Each question occupies exactly one order number. 

In contrast, after ``**********************************``, there can be one or more questions under each order number. 
Normally, answer ``N/A`` after ``Please enter here any further information that is necessary before a decision can be made: ``. 
Ensure that there is a space character between the colon at the end of the sentence and the answer ``N/A``. 
Except for the questions under the order numbers 6 and 10, for each question, answer ``Yes`` or ``No`` according to the comment list. 
Ensure that there is a space character between the question mark at the end of the sentence and the answer ``Yes`` or ``No``. 
For the question under the order number 6, answer ``Both``, ``Only the theory``, ``Only the application``, or ``Neither`` according to the comment list. 
Ensure that there is a space character between the question mark at the end of the sentence and the answer. 
For the question under the order number 10, if the target academic manuscript is not a review, answer ``N/A``. 
Otherwise, answer ``Yes`` or ``No`` according to the comment list. 
Ensure that there is a space character between the period at the end of the sentence and the answer. 

Return the string to ``SKILL.md``. 

## B. Academic conferences

## C. Academic publishers

### Frontiers

Initialize the string with the following value in the fence code block. 

```text
a. Is the quality of the figures and tables satisfactory? 
b. Does the reference list cover the relevant literature adequately and in an unbiased manner? 
c. Are the statistical methods valid and correctly applied (e.g., sample size, choice of test)? 
d. Is a statistician required to evaluate this study? 
e. Are the methods sufficiently documented to allow replication studies? 
Rigor: 
Quality of the writing: 
Overall quality of the content: 
Interest to a general audience: 
```

For Questions a and c, answer ``Yes``, ``No``, or ``Not Applicable`` according to the comment list. 
For Questions b, d, and e, answer ``Yes`` or ``No`` according to the comment list. 
For the remaining questions, answer 1, 2, 3, 4, or 5. The higher the value is, the higher the quality is in that aspect. 
Ensure that there is a space character between the question mark or the colon at the end of the sentence and the answer. 

If the recommendation is "Reject", initialize the rejection string with the following value in the fence code block. 

```text
Reason: 
Brief notes to reviewers: 
Brief notes to authors: 
```

Regarding ``Reason: ``, select one from ``Fundamental errors``, ``Ethical concerns``, and ``Author attitude`` according to the comment list. 
Regarding ``Brief notes to reviewers: ``, write a brief note in 30 words to state the core reason why the target academic manuscript should be rejected. 
Regarding ``Brief notes to authors: ``, write a brief note in 20 words that allows the authors to most significantly improve the quality of their writing. 
Ensure that there is a space character between the colon at the end of the sentence and the answer. 

Otherwise, initialize the rejection string as an empty string. 

Append the rejection string to the string. Return the string to ``SKILL.md``. 
