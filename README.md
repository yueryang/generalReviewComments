# 通用同行评审意见 / General peer-review comments

本存储库基于上百篇已审论文中的常见问题进行分类总结，形成通用学术论文审稿意见（Comments），其作用类似于香港大学 TALIC 为研究型研究生（Research Postgraduate Students，简称“RPg”）开设的教学相关课程中所使用的模板化反馈（Templated Feedback）。

当前版本为 "4.33.112+20261211.230000.000000000"。

## 1. 使用指南 / Instructions

当待审论文“命中”某一问题时，审稿人可直接将对应意见添加到意见列表中，并依照实际情况进行细化、补充、排序和标号。以下是一些注意事项。

1. 请勿将本文档中所有的审稿意见直接复制粘贴到一篇待审论文的审稿意见区域中，请仅将“被命中”的问题对应的审稿意见复制粘贴到相应的审稿意见区域中；
2. 一些较为优质的待审论文可能不含有本文档中的任一问题；
3. 对于一些并非通用的特定意见，请根据实际情况进行编写。

为便于检索，本存储库提供了 ``arrangeOrder.py`` 脚本，用于对同一节点下的子节点进行排序。
待排序文件需遵循 GitHub Markdown 规则，以便脚本正确解析其层级关系。
该脚本仅解析各级标题和围栏代码块，仅将各级标题开头以点连接的数字视为编号，随后应用以下规则进行排序。

1. 有编号者优先，有编号者之间的比较按版本号比较模式比较编号（类似于 ``sort -V``）。
2. 无编号者之间按照字符串比较方式进行比较，字符的大小由其码点决定。

本存储库为生成式人工智能（Generative Artificial Intelligence，简称“GenAI”）智能体（Agent）提供了一份 [``SKILL.md``](./SKILL.md)。
理论上，该技能不违反任何学术期刊或会议的 AI 审稿规范，因为本文档仅提供了无需理解内容即可检查出的基础性错误，且生成内容仍需人工复核。
甚至可编写确定性算法代码，针对某一目标学术论文逐条核对本文档中的问题。
如果某一生成式人工智能智能体在该技能运行期间拒绝审稿，请考虑更换模型，或使用确定性算法代码代替。

此外，本存储库提供了 ``computePaperCount.py`` 脚本，用于根据简历中按学术期刊或会议合并后的审稿经历计算总审稿篇数。

此处，强烈谴责某些期刊频繁邀约审稿（甚至送审应当在预审阶段打回而未在预审阶段打回的文章）却对审稿人稿件无理由秒拒（Desk-reject）的行为及由此导致的审稿人审稿量为其发文量数倍的现象。
强烈谴责某些学术出版社向同一审稿人日均送审数篇学术论文的做法以及“审稿数量不达特定要求则秒拒审稿人所投论文”的潜规则。

## 2. 排版问题 / Formatting issues

### 上级标题字号小于下级标题字号 / Higher-level heading font is smaller than a lower-level heading font

The font size of a higher-level section title should be set larger than that of a lower-level section title. 

### 不能出现在行首的标点符号出现在了行首 / Prohibited punctuation appears at the beginning of a line

Please check your manuscript editor. Normally, the editor should automatically handle punctuation marks that should not appear at the beginning of a line. However, this article currently has a large number of punctuation marks at the beginning of lines. 

### 作者单位列表字体不统一 / Inconsistent fonts in the affiliation list

Please make the font family used in the author list and affiliations consistent. 

### 全文字号统一难以区分上下级标题 / Uniform font size obscures the heading hierarchy

All the text shares the same font size in this paper, which makes it hard to convey a superior-subordinate relationship in typesetting. The authors may need to adjust the font. For example, the authors can consider using different font sizes for the titles of sections and the titles of subsections. Using bold, italics, and regular fonts in the same font size is also acceptable to distinguish the titles of sections, the titles of subsections, and the content text. 

### 分号后未接小写字母 / Letter after a semicolon is not lowercase

The paper uses a lot of semicolons. Since there is still disagreement on the use of semicolons in academic papers, I have no comments on the large-scale usage of semicolons. However, the authors must ensure that the semicolon is followed by the next paragraph without a paragraph break, and the first letter after the semicolon must be lowercase. 

### 多段落排版不正确 / Incorrect multi-paragraph formatting

The formatting of multiple paragraphs seems incorrect. There are two formats for writing multiple paragraphs. To use the indented writing style, the first paragraph is not indented, and each paragraph from the second onwards is left with three spaces at the beginning, with no blank lines between paragraphs. To use the aligned style, there is no space at the beginning of a paragraph (top-aligned), but there is a blank line between paragraphs. 

### 引号格式不统一 / Inconsistent quotation mark formatting

Some quotation marks are straight, and some are curved. Please standardize the quotation mark format. 

### 括号排版不正确 / Incorrect parenthesis formatting

Please always remember that any bracket (including but not limited to curly brackets, square brackets, parentheses, and equations enclosed by a pair of $) should be treated as a whole and typeset as a single word in the paper. Here are some examples. Hope they can be helpful. 

```text
This is an orange(fruit). -> Incorrect
This is an orange(fruit) . -> Incorrect
This is an orange(fruit)  . -> Incorrect
This is an orange (fruit). -> Correct
This is an orange (fruit) . -> Incorrect
This is an orange (fruit)  . -> Incorrect
This is an orange  (fruit). -> Incorrect
This is an orange  (fruit) . -> Incorrect
This is an orange  (fruit)  . -> Incorrect
```

```text
This is an orange(color)orange. -> Incorrect
This is an orange(color) orange. -> Incorrect
This is an orange(color)  orange. -> Incorrect
This is an orange (color)orange. -> Incorrect
This is an orange (color) orange. -> Correct
This is an orange (color)  orange. -> Incorrect
This is an orange  (color)orange. -> Incorrect
This is an orange  (color) orange. -> Incorrect
This is an orange  (color)  orange. -> Incorrect
```

### 数值和单位之间没有空格 / Missing space between a number and its unit

Except for "%", "℃", "°", and "$", a space character is required between numerals and units. 

### 文本出现了多个空格字符 / Multiple consecutive spaces in the text

There are two or more consecutive space characters in the text. Please use one space character only. 

### 文本应使用两端对齐而非左对齐 / Text should be justified rather than left-aligned

The text should be justified (aligned to both margins) rather than left-aligned. 

### 文章字体导致文章难以阅读 / Document font impairs readability

The font family used in this paper seriously affects readability. Please consider changing the font family. It is recommended to use "Times New Roman" as the font family. 

### 文章存在乱码字符 / Garbled characters in the paper

There are unrecognized characters in this paper. Please double-check the paper before submission. 

### 曲引号前后引号使用不正确 / Incorrect use of opening and closing curly quotation marks

The paper uses curved quotation marks. However, the opening and closing quotation marks are not written correctly. Please use the correct directional quotation marks to express the opening and closing quotation marks. 

### 标点符号后面未加空格 / Missing space after punctuation

When a non-prefix punctuation symbol, such as a period, comma, semicolon, or colon, is followed by a word or letter, there should be, and only should be, one space character between the punctuation symbol and the following word or letter. 

### 返修高光字体颜色对人眼睛不友好 / Revision highlight color is visually uncomfortable

While I truly appreciate the detailed changes highlighted in the revised version of the manuscript, using font colors like yellow to highlight the changes can be unfriendly to human eyes. Please consider using colors such as red, blue, green, or orange instead. 

## 3. 写作 / 3. Writing

### 3.1 元数据 / Metadata

#### 返修提交的材料不全 / Incomplete revision submitted

A satisfactory revision should include a clean version of the manuscript without any traces, a marked version of the manuscript with changes highlighted, and a point-by-point response to the reviewers. 

#### 文章含有 AI 注入提示词 / AI-injected prompts found in the manuscript

AI-injected prompts are found in the manuscript. While I can understand the authors' hope that their paper will be fairly reviewed by a human reviewer instead of an AI agent, please remove those prompts, as this behavior constitutes scientific misconduct. 

#### 文章含有人类不可见的隐藏内容 / Content invisible to human reviewers found in the manuscript

This manuscript contains content invisible to human reviewers when they read the manuscript in normal mode. Please remove such content to ensure that all substantive information is visible and accessible to reviewers in normal reading mode and to comply with the journal’s transparency and submission requirements. 

#### 点对点回复修改了审稿人的原始表述 / Point-by-point response altered the reviewers' original wording

While I appreciate the revisions and the point-by-point response from the authors, I would like to remind them that, in the point-by-point response, each reviewer comment should be quoted verbatim. 

#### 返修提交态度不认真 / Insufficient care in the revised submission

While I appreciate the revisions made by the authors, I would like to remind them of the point-by-point response to the reviewers. That is, each corresponding response should have more words than the corresponding comment for most comments. It will be more polite and better reflect the authors' serious attitude, compared with the situation where each response has fewer words than the corresponding comment for all comments. 

### 3.2 结构 / Structure

#### 组件穿插 / Interspersed components

The manuscript contains interspersed components. Content belonging to one component is interrupted by content from another component. Please reorganize the manuscript so that each component appears as a single contiguous block, and move any misplaced content to its corresponding component. 

#### 跨级跳跃 / Skipped heading levels

This academic manuscript suffers from a problem with its writing style and structure, specifically that some levels are skipped. For example, some first-level headings and third-level headings directly skip over second-level headings, which is not allowed. That is to say, between the titles of Section X and Section X.Y.Z, there should be a title of Section X.Y. Subsequently, there should be an introductory paragraph between the titles of Section X and Section X.Y and between the titles of Section X.Y and Section X.Y.Z. 

#### （小）节标题以冒号结尾 / Section or subsection title ends with a colon

Please remove the colons at the end of the titles of the sections and subsections. 

#### （小）节标题序号格式不一致 / Inconsistent order number formatting in section and subsection headings

There should be an order number at the beginning of each section and subsection heading. 

#### （小）节标题未使用陈述语气 / Section or subsection title is not declarative

Some section and subsection titles contain interrogative, rhetorical, or hypophora tones. I suggest revising them into declarative or nominal forms. 

#### （小）节标题没有序号 / Section or subsection headings have no ordering

There should be an order number at the beginning of each section and subsection heading. 

#### （小）节标题缩进量不统一 / Inconsistent indentation of section or subsection titles

The section, subsection, and subsubsection titles have inconsistent indentation counts. The simplest way to handle this issue is to remove all the indentation before these titles. Otherwise, the authors may need to make the indentation count of these titles increase, decrease, or remain constant in an arithmetic sequence as the level increases, while keeping the same indentation count for the titles at the same level. 

### 3.3 标题 / Title

#### 手稿主副标题排版存在误导性 / Misleading typesetting of the main title and the subtitle

The current typesetting of the main title and the subtitle in the academic manuscript can be misleading. Please format the subtitle in a smaller font size than the main title and ensure that the subtitle is not bold while the main title is not bold. 

#### 手稿有三个或以上的标题 / Three or more manuscript titles

An academic manuscript should provide at most two academic manuscript titles. It is highly recommended to have one academic manuscript title. 

#### 手稿没有标题 / No academic manuscript titles

Please provide a title for this academic manuscript.  

#### 手稿的两个标题不构成主副关系 / The two titles do not constitute a main title and a subtitle

The two titles do not constitute a main title and a subtitle. Please revise them so that one serves as the main title and the other as its subtitle. 

#### 文章标题冒号后面首字母未大写 / First letter after a colon in the title is not capitalized

Please capitalize the first letter after the colon in the title of the paper. 

#### 文章标题大小写不统一 / Inconsistent capitalization in the title

As for the paper title, the authors should either capitalize the first letter of each content word or capitalize the first letter of the title and the first letter after the period, the question mark, and the colon. Please note that proper academic terms with established capitalization conventions should always retain their original letter casing, regardless of their position in a sentence. 

#### 文章标题太长 / Title is too long

The title is too long. Please shorten the title. A recommended maximum word count is 15. 

#### 文章标题未使用陈述语气（使用了疑问、反问或设问语气） / Non-declarative title using an interrogative or rhetorical form

The current paper title contains an interrogative, rhetorical, or hypophora tone. I suggest revising it into a declarative or nominal form that conveys the study's focus or central claim. 

### 3.4 作者与单位 / Authors and affiliations

#### 使用了不正规的邮箱 / Use of an informal email address

The current emails used for academic paper submission are informal. Please try to use institute-qualified emails. If it is difficult to use institute-qualified emails (e.g., if an institute-qualified email system often misses emails), a better option would be to use Gmail, where the email address should start with an English letter, and the length of the email address should be appropriate. 

#### 双盲同行评审文章暴露姓名单位 / Names and affiliations disclosed in a double-blind peer-review academic manuscript

While the academic manuscript was sent for double-blind peer review, it exposes the names and affiliations. If the authors want to show their names and affiliations in the paper, please select a journal or conference that supports single-blind peer review and select single-blind peer review during submission. 

#### 小规模的论文被过多位作者署名 / Small-scale papers co-authored by too many authors

The manuscript lists a relatively large number of authors for a study of this scope. I would encourage the authors to clarify the specific contribution of each author and to confirm that all listed authors meet the journal’s authorship criteria (e.g., ICMJE/CRediT). If any individual does not meet these criteria, please consider removing them from the author list or acknowledging them appropriately. A clear author contribution statement would help the editors and readers assess this. 

### 3.5 摘要 / Abstract

#### 摘要太短 / Abstract is too short

The Abstract is too brief. It is recommended to disclose more details about the logical progression of the research problems, methodologies, quantitative results, and conclusions. 

#### 摘要太长 / Abstract is too long

The Abstract is too long. Please refine the expression to simplify the Abstract. 

#### 摘要数量不正确 / Incorrect number of Abstracts

There should be an Abstract for an academic manuscript. 

#### 摘要由每个节的总结拼接而来 / The Abstract is a compilation of summaries from each section

Please do not merely compile section summaries. A satisfactory Abstract highlights the logical progression of the research problems, methodologies, quantitative results, and conclusions. 

#### 摘要结尾处无具体数据 / No specific data at the end of the Abstract

The Abstract lacks quantitative results. Key findings should be presented as quantitative outcomes to strengthen their impact at the end of the Abstract. 

#### 摘要结构松散 / Loose Abstract

While the Abstract covers the topic, its writing is somewhat loose. It is recommended to highlight the logical progression of the research problems, methodologies, quantitative results, and conclusions. 

#### 科学或工程类文章摘要分点 / Bulleted Abstract in an academic manuscript from scientific or engineering

The writing style of the Abstract is currently the writing style of academic manuscripts that come from the arts. The Abstract of academic manuscripts that come from science and engineering should be written in one paragraph without conceptual elaboration. 

### 3.6 关键词 / Keywords

#### 关键词大小写不匹配 / Inconsistent capitalization of keywords

While keeping the professional writing of the academic terms, please capitalize the first letter of the first word of each keyword, or capitalize the first letter of the first word and all the content words of each keyword. 

#### 关键词字段标签不正确 / Incorrect keyword field label

Please use "Keywords: " in bold as the field label and place it at the beginning of the keyword list. 

#### 关键词字段标签拼写不正确 / Incorrect keyword field label spelling

The "Key words" should be written as "Keywords". 

#### 关键词数量太多 / Too many keywords

Too many keywords are provided. Please reduce the number of keywords. 

#### 关键词空格使用不当 / Incorrect use of space character in keywords

There should be no space characters between the word "Keywords" and the colon after it. There should be one, and only one, space character between the colon after the word "Keywords" and the first keyword. 

#### 没有关键词 / Missing keywords

Please provide the keywords for this paper after the Abstract. 

### 3.7 引言 / Introduction

#### 引言写得不好 / Poorly written introduction

The Introduction section is not well-written. The Introduction section should briefly contain the related background, the limitations of the current existing (state-of-the-art) methods, research motivation, proposed methodologies, research contributions, and the paper's structure statements. 

#### 引言只有一个小结 / Only one subsection in the Introduction

There is only one subsection in the Introduction section. It is highly recommended to remove the subsection structure. Otherwise, please ensure that there are at least two subsections in the Introduction section. 

#### 引言研究背景过长 / Too much research background in the Introduction

The authors use too many words to describe the research background in the Introduction section. Please consider moving some of them to the Related Work section, immediately after the Introduction section. 

#### 引言结尾未列举贡献点或未提供剩余文章结构 / Introduction does not end with contributions or the paper organization

Please list the contributions and subsequently provide the structure statements for the remaining sections at the end of the Introduction section. 

#### 科学或工程类文章引言分节 / Sectioned Introduction in an academic manuscript from science or engineering

Normally, the Introduction section of an academic manuscript that comes from science or engineering should not include subsection or subsubsection structures. 

### 3.8 正文各节 / Body sections

#### Related Work 没有对比 / No comparison in the related work section

The Related Work section should compare the differences between the previous works, identify their shortcomings, and explain why the proposed method can outperform others. 

#### 上下级结构标题直接连接 / Adjacent parent and child section headings

The title of the superstructure cannot be directly connected to the title of the subordinate structure. Please add an introductory paragraph between the two. 

#### 存在大量的短（小）节或（小）节被用于枚举用途 / Numerous short sections or sections used for enumeration

There are many short subsubsections in this paper, where there is only a short paragraph in each of these subsubsections. In this case, it is recommended to make the first sentence of each subsubsection heading bold in the following paragraph. 

#### 存在大量短段落 / Numerous short paragraphs

There are many short paragraphs. Please consider merging some of them. 

#### 存在疑似（小）节标题的独行文字但未加粗或添加序号且此独行文字适合放在下接自然段的段首 / Standalone text resembling a section heading should begin the following paragraph

There seem to be some short titles in stand-alone lines. I agree that those should not be made subsubsection titles. Meanwhile, I would like to recommend making each of them the first sentence of the following paragraph. 

#### 实验未提供数据集、数据集链接或数据描述难以复现 / Missing dataset, dataset link, or reproducible data description

There are no datasets, links to datasets, or data descriptions in the experiments, which makes it hard to reproduce. 

#### 实验没有提供实验环境 / Experimental environment not provided

Please provide the experimental environment, which is recommended to be written as the first subsection of the Experiments section. 

#### 实验结果复制了原论文的结果而非自己复现 / Experimental results replicate the original paper's results rather than being independently reproduced

Some results of the baseline experiments are directly copied from the original paper, which is incorrect, as the experimental environments probably differ. The authors need to reproduce and conduct the baseline experiments independently. Please make sure all the experimental environments are the same across all the baselines and the proposed method. 

#### 实验评估指标没有公式或没有打箭头 / Evaluation metrics lack formulas or directional arrows

I appreciate that the authors use multiple evaluation metrics to evaluate and compare different methods. However, some evaluation metrics are better when the value is higher, while others are better when the value is lower. The authors should provide the formulas for these evaluation metrics and mark each evaluation metric with an up or down arrow accordingly to the right of it in the table header. 

#### 正文各节分节过于频繁 / Excessive sectioning

Some sections are divided into too many subsections, resulting in too little content in each subsection. Please reorganize the sections and subsections. 

#### 正文各节没有小节 / No subsections in body sections

There are no subsections in any of the body sections. Please consider dividing the body sections into subsections to further structure this manuscript. 

#### 算法文章没有复杂度分析 / No complexity analysis in an algorithm paper

This academic manuscript mainly focuses on algorithms. However, there is no time or memory complexity analysis. 

#### 综述手稿只“综”不“述” / The review manuscript summarizes without critical discussion

A review should investigate the development of a specified topic, make comparisons between different methodologies in this field, vividly describe the current state-of-the-art methods, and propose possible future research directions. 

#### 缺乏重要的节 / Missing essential sections

This academic manuscript lacks important sections. An academic paper should at least include, from beginning to end, an Abstract, an Introduction section, a Related Work section, a Methodology section, an Experiments section, a Results and Discussion section, a Conclusion section, some appendix sections (optional), and a References section. For the sections between the Introduction section and the Conclusion section, there should be suitable subsections. This can directly lead to a rejection decision. 

### 3.9 结论 / Conclusions

#### 结论太长 / Conclusion is too long

The Conclusion section is a little long and includes subsections. Normally, there should be no subsections in the Conclusion section. Please consider creating a subsection entitled Summary in the Results and Discussion section, moving the content of the current Conclusion section to the Summary subsection, and inserting a new Conclusion section after the Results and Discussion section with brief paragraphs concluding the whole work and presenting possible future research directions. 

#### 结论局限性多于优势 / Conclusion emphasizes limitations more than strengths

Writing limitations more than conclusions will make reviewers feel that the shortcomings overshadow the contributions. This imbalance may create a negative final impression, suggesting that the work is defined more by what it failed to do than by what it successfully accomplished. It may further make the research appear tentative, incomplete, or lacking in confidence and forward momentum. 

#### 结论没有展望 / Conclusion lacks future work

The paper should strive for objectivity. The authors should consider analyzing the limitations of this paper and proposing some possible future research directions based on those limitations at the end of the Conclusion section. 

### 3.10 文后各节 / Back matter sections

#### 数据可用性声明仅当有请求时才提供 / Declare in the data availability statement that data will only be available on request

Please proactively disclose the data, implementations, and configurations in a public GitHub repository with a runnable YML GitHub workflow provided. 

#### 数据可用性声明在论文发表后才公开 / Declare in the data availability statement that data will only be publicly available after publication

I can understand that the authors decide to publish their data after the publication. Please be reminded to publish them immediately after publication. 

#### 文后各节标题有序号 / Back matter section headings contain order numbers

The headings of each back matter section should not contain order numbers. Please remove the order numbers from these headings. 

#### 未声明数据可用性 / Missing data availability statement

It would be better to include a Data Availability section to release the datasets, algorithm implementations, and configurations to support reproducibility. One of the best ways is to publish them in a GitHub repository with a runnable GitHub workflow. 

#### 涉及人体数据但未提供伦理审查声明 / Human-subject data without an ethics review statement

Please add ethical consideration statements, as this paper involves data from human subjects. The authors should attempt to obtain ethical approval from their university and submit the approved document as supplementary materials to the journal. 

### 3.11 参考文献 / References

#### 参考文献不存在 / Non-existent references cited

Some non-existent references were cited. Please double-check the reference list before submission. 

#### 参考文献仅涵盖近三年文献 / References cover only the most recent three years

I appreciate that the authors have made a thorough investigation of the state-of-the-art research, and that all the references cited were published in the last 3 years. However, I am concerned that the authors might have left out earlier classic literature. Therefore, I recommend that the authors cite some classic literature to briefly discuss the development of the research direction of this paper. 

#### 参考文献列表格式不统一 / Inconsistent reference list formatting

The styles of the references in the reference list are not uniform. Please use only one style (e.g., GB/T, APA, or MPA) throughout the paper. Except for the online resource citations, please keep or remove the links uniformly. 

#### 参考文献未正确区分大小写或使用了全大写 / Incorrect capitalization or all-caps text in references

Please check the case of the letters in the author names, paper titles, and publication names in the reference list. 

#### 参考文献的 DOI 不存在 / Non-existent DOIs of references

The DOIs of some cited references cannot be resolved. Please double-check the reference list before submission. 

#### 参考文献的标题不正确 / Incorrect References heading

Please use "References" as the heading for the References. 

#### 参考文献过时 / Outdated references

Please cite more references published in the last 3 years and conduct an up-to-date investigation. Subsequently, please update the background statements in this paper. 

#### 参考文献风格序号使用的括号不是方括号 / Reference numbers do not use square brackets

Regarding the reference list, it does not appear to be a publicly acknowledged one. Maybe the authors need to use square brackets to include the order numbers. 

#### 在线资源引用格式不正确 / Incorrect citation format for online resources

Please use the correct citation format to cite the online resources. 

#### 引用了 arxiv 或其它 preprint 的文献 / Citation of arXiv or other preprints

The authors are advised to update the references that are currently on arXiv or other preprint servers to their formally published counterparts, as this improves the archival quality of the manuscript. 

#### 引用记号的编号是硬编码 / Hard-coded citation numbers

The in-text citation marks in the manuscript are hard-coded and lack proper hyperlinks. The authors should ensure that each citation can be clicked to directly jump to the corresponding reference(s) in the reference list. 

#### 文章投稿至十分高质量的期刊或会议但引用了十分低质量的期刊或会议的文章 / Low-quality sources cited in a submission to a highly selective journal or conference

It is not recommended that authors cite papers indexed in journals under warning or EI-indexed conferences not recommended by the CCF. 

#### 文章有参考文献但未在正文显式引用 / References are listed but not explicitly cited in the main text

While the paper has offered a reference list at the end of the paper, the references are not cited in the text. The authors should cite all the references in the text, where their in-text views and statements that need to be supported can be supported by the references cited near them. 

#### 期刊卷号与页码之间没有逗号 / Missing comma between journal volume and page numbers

The reference list contains inconsistencies in formatting. For journal articles, please ensure a comma is placed between the volume (and issue) number and the page number or article number. 

#### 正文中三人或以上的作者书写不正确 / Incorrect in-text formatting for three or more authors

In English academic writing, when citing a work with three or more authors, it is standard practice to use only the last name instead of the full name of the first author, followed by "et al. ". This convention applies across major citation styles, including GB/T, APA, and MLA. 

#### 正文中引用记号不正确 / Incorrect in-text citation markers

The in-text citation marks are not used correctly. Please refer to the appendix for more details. 

Initially, the in-text citation marks should be placed right after the statements that require support from one or more references, instead of always being placed at the end of the sentence. For example, the in-text citation marks can be placed right after the authors of the references. Always placing the in-text citation marks at the end of a sentence is the standard in writing Chinese academic papers, but it violates the standard in writing international academic papers. Secondly, each in-text citation marker should be treated as an English word in typesetting. If an in-text citation marker has a word next to it on one side, there should be a space character between the word and it on that side. Thirdly, when there are three or more references with continuous numbers cited in the same place, it should start with the first number of the continuous numbers, followed by a hyphen, and followed by the last number of the continuous numbers. When there are multiple references with non-continuous numbers or two references (whether with or without continuous numbers) cited in the same place, the numbers of these references should be placed in the same square brackets and separated by a comma and a space. For example, "There is evidence [1, 2, 4-8, 10, 16, 20-25, 32] proving this. " should be a correct example. 

### 3.12 附录 / Appendix

#### 影响审稿 / Appendix contains content that affects peer review. 

The Appendix contains some important details that should be put in the body section. Please consider moving them to the corresponding section. 

#### 正文冗余 / Body contains appendix-level details

Details like the experimental logs should not be put in the body section. Please consider moving them to the Appendix. 

### 3.13 期刊需求 / Journal requirements

#### 3.13.1 没有高光 / Missing highlights

As suggested by the journal, the authors need to enumerate some highlights. The expressions of the highlights should be different from the contributions listed at the end of the Introduction section. 

#### 3.13.2 没有图形摘要 / Missing graphical abstract

As suggested by the journal, the authors need to provide a graphical abstract. 

### 3.14 多媒体 / Multimedia

#### 全文没有图表 / No figures or tables throughout the academic manuscript

There are no figures or tables in this academic manuscript. This can lead to a direct "reject" decision. 

#### 公式问题 / Equation issues

##### 公式与上下文不衔接 / Equation Is Not Integrated with the Surrounding Text

The equations should be consistent with the context. In other words, each equation should be regarded as a part of the sentence. The punctuation mark at the end of the last statement before the equation should connect the statement and the equation smoothly, if there is one. The punctuation mark at the end of the equation should correctly connect the equation and the following statement. 

##### 公式中的等差数列列举时未写出规律中的前两项 / First Two Terms Omitted When Listing an Arithmetic Sequence in an Equation

It is recommended to change the notation to make it in the form of $1, \dots, n$ to $1, 2, \cdots, n$ in all equations. Listing the first two values before the ellipsis can make the arithmetic progression explicit and avoid any ambiguity about the step size, especially when the index starts from a value other than 1 or when the increment is not 1. Please update all the related notations in this paper. 

##### 公式中首次出现的变量没有被解释 / Variables Not Explained at First Appearance in an Equation

Variables that appear for the first time in an equation should be explained after the equation. 

##### 公式太长 / Equation Is Too Long

If the equation cannot be written on one line with the equation marker, please insert a line break before the appropriate plus or minus sign and ensure that the left side of all lines starting from the second line does not extend beyond the leftmost side of the first line. 

##### 公式序号越界 / Equation Number Extends Beyond the Margin

The serial numbers of the equations between lines should not go beyond the right boundary. 

##### 公式是截图或公式排版不规范 / Equation Is a Screenshot or Is Improperly Typeset

Please use a correct equation editor to edit the equations. 

##### 分式括号未能涵盖公式中的分式内容 / Parentheses Do Not Enclose the Entire Fraction

Please ensure that the brackets are large enough to enclose the entire fraction within the equations. 

##### 变量未以数学形式倾斜 / Variables Are Not Italicized in Mathematical Form

For symbols representing variables, they should be in mathematical italics. In other words, single-letter variables should be in italics, and variables containing multiple letters should be in textual italics. 

##### 变量没有被正式定义 / Variables Are Not Formally Defined

Variables are not defined in the standard academic form. 

##### 变量直接使用英文单词 / English Words Used Directly as Variables

For variables consisting of multiple letters, please consider using a simple single letter or single Greek letter to represent them, with a number in the lower right corner to distinguish them if necessary. Otherwise, please make the variables in textual italics (using "\textit{}" in the mathematics environments in LaTeX). 

##### 行内公式排版过于突兀 / Inline Equation Is Visually Disruptive

The in-line equations are not properly formatted. When reading, they may be abrupt, which may affect the reader's experience. 

##### 行间公式下接变量解释不规范 / Improper Variable Explanations Following a Display Equation

If the variables in the equations are to be explained on the next line, the explanation should be preceded by the word "where" written at the beginning of the line without spaces and in lowercase. 

##### 行间公式未居中 / Display Equation Is Not Centered

Equations between lines should be centered. 

##### 角标不正确 / Incorrect Subscripts or Superscripts

Places that require superscripts (including superscripts and subscripts) should use superscripts correctly. 

#### 图 / Figures

##### 使用了 Lena / Use of the Lena Image

The Lena image is no longer recommended for use in academic experiments. Please use other graphical materials instead. 

##### 图不清晰 / Unclear Figures

The figures are not clear enough. Please improve their quality and resolution. Please embed figures in the form of a PDF or vector graphics, like EPS, if using LaTeX. 

##### 图中文字的字体与普通文本中文字的字体不一致 / Figure Text Font Is Inconsistent with the Main Text

The font families of the text (excluding code) in the figures should be changed to "Times New Roman" so that they can be aligned with the font family of the main text. 

##### 图使用了一条线的箭头 / Figure Uses Single-Line Arrows

Using arrows whose body is a single line in figures is not formal in academic writing. Please use arrows whose bodies have a suitable width in the figures. 

##### 图太抽象 / Figure Is Too Abstract

The figures are too abstract. Please optimize the figures to convey more precise information. 

##### 图太过鲜艳 / Figure Colors Are Too Vivid

The color matching of some figures is too sharp. Please use milder colors. 

##### 图序号非常混乱 / Highly Inconsistent Figure Numbering

The figure numbering is very messy. Please reorganize the ordering to ensure they are continuously ascending and unique throughout the paper, and update the references to them in plain text accordingly. 

##### 图是软件截图 / Figure Is a Software Screenshot

Normally, screenshots of software are not allowed in academic writing. 

##### 图标题位置不正确 / Incorrect Position of the Figure Caption

A caption of a figure should be placed after the figure body. 

##### 图没有标题 / Figure Has No Caption

A caption should be provided after each figure. 

##### 图清晰但太小 / Figure Is Clear but Too Small

Some figures are small, which requires readers to zoom in to view (though they are still clear after zooming in). Please enlarge them. 

##### 图片周围有大量空白 / Excessive Whitespace Around the Figure

Please consider trimming the excessive white space along the edges of the figures. 

##### 图片脚注格式不正确 / Incorrect Figure Footnote Format

The footnotes of the figures are not typeset well. Please explain the figures directly at the end of the figure captions. 

##### 子图没有子标题 / Subfigures Have No Subcaptions

Regarding the figures containing subplots, for each subplot, there should be a caption below it, consisting of a marker (like (a), (b), and (c)) and a description separated by a space. The caption of each subplot should be editable outside the subplot instead of being embedded in the subplot. The authors can retain the descriptions marked (a), (b), (c), etc. in the main captions of the figures. 

##### 子图被嵌为一个大图 / Subfigures Embedded as a Single Large Image

Regarding figures containing subplots, the authors are advised to restructure the multi-panel layout. Each subfigure's caption, prefixed with labels (a), (b), (c), etc., should be placed directly below the subfigure and horizontally centered with respect to the subfigure. The overall figure caption should be placed at the very bottom, below all subfigures, to ensure a professional and legible presentation. 

If the authors do not know how to typeset, please submit the source files for each subplot separately, rather than a single source file combining, concatenating, or embedding all the subplots into one large figure, to the journal. 

#### 多媒体体例不统一 / Inconsistent formatting of multimedia elements

A caption for a figure and a table should either be a complete sentence or a noun phrase (or descriptive phrase) without a period. Please ensure consistency in the captions. 

##### 多媒体元素序号和标题之间没有冒号或句号 / No colon or period between a multimedia element number and its title

Regarding the caption of each multimedia element, such as figures, tables, equations, and algorithms, which consists of a number, a title, and a description, there should be a colon with a space character or a period with a space character between the number and the title. Taking a figure as a multimedia caption example, "Fig. 1: This is a figure. This proves that our proposed method is the optimal one. " is a good caption of a figure. In addition, the punctuation in the caption follows the same rules as the punctuation in the plain text. Additionally, a space character is required after a period or a colon before an English word can follow. 

##### 多媒体元素应当尽可能放置在首次被提及的段落下方 / Multimedia elements should be placed below their first mention

Multimedia elements, like figures, tables, equations, and algorithms, should be placed below the paragraph where they are first referenced, if possible. 

##### 多媒体元素未被显式引用 / Multimedia elements are not explicitly referenced

The paper presents some multimedia elements like figures, tables, equations, and algorithms, but some of them are not referenced explicitly by statements in the plain text. The authors need to guarantee that each multimedia element is referenced explicitly by statements in the plain text. 

#### 算法（伪代码） / Algorithms and pseudocode

##### 伪代码关键字未加粗 / Pseudocode keywords are not bold

Keywords in pseudocode, such as "For" and "End For", should be in bold. 

##### 伪代码被具体为（某种）编程语言 / Pseudocode Is Written in a Specific Programming Language

Normally, in pseudocode, we use a single equals sign to express the equality relationship. The double equals sign is typically used in specific programming languages rather than in academic papers. When we need to denote assignment in pseudocode, we usually use $\gets$, which is a leftward arrow-like symbol. 

##### 未使用三线结构 / Three-Line Format Not Used

The authors can consider using a three-line table to format the algorithms, where the first two lines surround the caption of the algorithms, and the last line serves as the ending line of the algorithm structure. 

##### 算法文章没有伪代码 / No Pseudocode in an Algorithm Paper

This academic manuscript mainly focuses on algorithms. However, there are no algorithms or pseudocode in this paper. 

##### 算法是截图 / Algorithm Presented as a Screenshot

Please make the algorithms editable. Using screenshots as algorithms is not allowed. 

##### 算法标题位置不正确 / Incorrect Position of the Algorithm Caption

A caption of an algorithm should be placed between the first two lines of the algorithm. 

##### 算法没有标题 / Algorithm Has No Caption

A caption of an algorithm should be placed between the first two lines of the algorithm. 

##### 算法脚注格式不正确 / Incorrect Algorithm Footnote Format

The footnotes of the algorithms are not typeset well. Please ensure that all footnotes use a consistent smaller font size compared to the algorithm body, and that they correctly correspond to the things that need to be explained. The footnotes are aligned to the left of the document or the column. Identifiers (symbols or numbers) in the footnotes are aligned with the last character of the identifier. There is a space between the identifier and the explanation of the identifier, and these spaces are also aligned. Using the ``threeparttable`` environment is a satisfying choice if LaTeX is used for formatting. Otherwise, please consider moving all the footnotes of the algorithms to the end of the captions. Nonetheless, this is not a good choice. 

##### 过程使用冗余文字描述 / Procedure Described with Redundant Text

The authors tried to describe some complex procedures in words, which leads to wordy paragraphs. Please try to use algorithms or pseudocode instead. 

#### 表 / Tables

##### 未使用三线表 / Three-Line Table Format Not Used

Please format the tables in the three-line table format. If comparison is involved, please make the optimal values of each comparison group bold. 

##### 表是截图 / Table Presented as a Screenshot

Please make the tables editable. Using screenshots as tables is not allowed. 

##### 表标题位置不正确 / Incorrect Position of the Table Caption

A caption of a table should be placed before the table body. 

##### 表格的列与列之间间隔太远 / Excessive Spacing Between Table Columns

Please consider reducing the excessive white space between the columns. 

##### 表格脚注格式不正确 / Incorrect Table Footnote Format

The footnotes of the tables are not typeset well. Please ensure that all footnotes use a consistent smaller font size compared to the table body, and that they correctly correspond to the things that need to be explained. The footnotes are aligned to the left of the document or the column. Identifiers (symbols or numbers) in the footnotes are aligned with the last character of the identifier. There is a space between the identifier and the explanation of the identifier, and these spaces are also aligned. Using the ``threeparttable`` environment is a satisfying choice if LaTeX is used for formatting. Otherwise, please consider moving all the footnotes of the tables to the end of the captions. Nonetheless, this is not a good choice. 

##### 表没有标题 / Table Has No Caption

A caption should be provided before each table. 

### 3.15 其它 / Others

#### 交叉学科文章写作风格混乱没有侧重 / Unfocused writing style in an interdisciplinary paper

This academic manuscript is interdisciplinary research. If it is more likely an engineering topic, the authors should consider using the writing style of an engineering research paper to conduct the writing and consider submitting the paper to a journal covering engineering topics. Otherwise, the authors should focus on explaining the principles by treating engineering methods as tools for proving their findings. 

#### 使用了不正规的序数词进行枚举 / Use of informal ordinal adverbs in enumerations

The enumerative adverbs "first", "second", "third", etc., are somewhat informal in academic writing. Please try to adjust the expressions. If enumerative adverbs must be used, it would be preferable to replace them with the more formal adverbial forms "firstly" (or "initially"), "secondly", "thirdly", etc. This adjustment would better align the manuscript's register with conventional academic style. 

#### 全文没有量化数据 / No quantitative data throughout the paper

There are no quantitative data throughout the paper, which is not acceptable in academic papers. Please use adequate quantitative data to support the findings. 

#### 全文量化数据太少 / Insufficient quantitative data throughout the paper

Please provide more quantitative data. 

#### 国际期刊出现意义不明的中文 / Unexplained Chinese text in an international journal manuscript

As this paper is submitted to an international journal, please check the Chinese characters carefully. If they are necessary, please add translations near them. 

#### 国际期刊出现意义不明的其它语言 / Unexplained non-English text in an international journal manuscript

There are some statements written in non-English languages. As this paper is submitted to an international journal, please check them carefully. 

#### 文章存在大量不明符号 / Numerous unexplained symbols

There are too many alternative symbols used in this paper. If these symbols are written on purpose, please use superscript or subscript format to format them and explain them. 

#### 文章存在枚举 / Use of enumerations in the paper

There are many enumerations in this paper, which makes the paper sound less academic. Please reduce the use of enumerations. 

#### 文章存在独句成段现象 / Single-sentence paragraphs

Please avoid paragraphs containing only one sentence. 

#### 文章存在疑似 AIGC 枚举 / Suspected AIGC-generated enumerations

There are many enumerations in this paper, which read like AIGC. The authors need to refine the language and presentation. Meanwhile, please avoid copying AIGC and complex symbols in academic writing. 

#### 文章英语表达欠佳难以理解 / Poor English expression to follow

The manuscript contains numerous typographical errors, inconsistent formatting, wordy expressions, and incomplete sentences. It is very challenging for readers to follow the paper. A thorough language and formatting revision is required. 

#### 文章语气过于肯定 / Overly assertive tone

The prose overstates certainty. Please use a neutral academic tone. 

#### 文章部分句子因果关系过于强烈 / Overstated causal relationships in some sentences

In several sentences of the manuscript, the causal relationships are stated more strongly than the evidence appears to support. Using "since" and "as" instead of "because" can somewhat help solve this issue. 

#### 无学术写作结构 / No academic writing structures

This academic manuscript does not follow academic writing standards. An academic paper should at least include, from beginning to end, an Abstract, an Introduction section, a Related Work section, a Methodology section, an Experiments section, a Results and Discussion section, a Conclusion section, some appendix sections (optional), and a References section. For the sections between the Introduction section and the Conclusion section, there should be suitable subsections. This can directly lead to a rejection decision. 

#### 机翻味重 / Overly literal machine-translation style

The English is not well written. Some English expressions read like the result of machine translation. 

#### 缩写或简称使用不当 / Improper use of abbreviations or short forms

The abbreviations of the academic terms are not used correctly. Each academic term whose abbreviation is going to be used frequently in a section should be given its full name, followed by its abbreviation in a pair of parentheses, when it first appears in that section. Subsequently, please always use the abbreviation throughout that section. 

## 4. 回复 editors / Replying to editors

请更改“Dear”后的称呼（如适用），并在“Yours sincerely”的下一行书写姓名和单位，如果不是第一次，可以在邮件正文第一句的第一个 for 之前加上“again”。

### 4.1 论文审稿 / Peer-review

#### 4.1.1 接受审稿邀请 / Accepting a review invitation

```text
Dear Editors, 

Thank you for the invitation and for your trust in me. 
I am willing to help review the paper. 
Please send me the review materials when you are available. 
Best regards. 

Yours sincerely, 
..., ...
```

#### 4.1.2 审稿邀请因已接受邀请的审稿人数量足够或已提交的审稿报告数量足够而被系统提示不再需要 / Review invitation withdrawn because enough reviewers accepted or enough reports were submitted

```text
Dear Editors, 

Thank you for the invitation and for your trust in me. 
Before I can accept your invitation and submit my review comments, the number of reviewers who have accepted the invitation or have even submitted their comments seems adequate. 
After I logged in to the system via the link today, the system told me that the review request for this paper is no longer needed. 
Should you have further review invitations, please do not hesitate to contact me. 
Looking forward to our next collaboration. 
Best regards. 

Yours sincerely, 
..., ...
```

#### 4.1.3 登入系统完成审稿邀请接受流程时审稿系统提示已关闭

```text
Dear Editors, 

Thank you for the invitation and for your trust in me. 
When I logged in to accept your invitation, the system showed the review status as closed. 
Should you have further review invitations, please do not hesitate to contact me. 
Looking forward to our next collaboration. 
Best regards. 

Yours sincerely, 
```

#### 4.1.4 审稿完成 / Review completed

```text
Dear Editors, 

Thank you for the invitation and for your trust in me. 
The review is finished, and the peer-review report has been submitted. 
I am willing to review the paper again if there is a future review. 
By the way, I would appreciate it if I could receive a review certificate. 
Looking forward to our next collaboration. 
Best regards. 

Yours sincerely, 
..., ...
```

#### 4.1.5 收到审稿证书 / Acknowledging receipt of a review certificate

```text
Dear Editors, 

Thank you so much for the review certificate. 
The certificate looks nice and is well-stored. 
Looking forward to our next collaboration. 
Best regards. 

Yours sincerely, 
..., ...
```

### 4.2 常任审稿人 / Board reviewer

#### 4.2.1 接受期刊常任审稿人邀请（不附 CV） / Accepting an invitation to be a board reviewer without a CV

```text
Dear Editors, 

Thank you for the invitation and for your trust in me. 
I am willing to serve as a board reviewer for your journal. 
Should you need more information, such as a CV, please do not hesitate to contact me. 
Best regards. 

Yours sincerely, 
..., ...
```

#### 4.2.2 接受期刊常任审稿人邀请（附 CV） / Accepting an invitation to be a regular journal reviewer with a CV

```text
Dear Editors, 

Thank you for the invitation and for your trust in me. 
I am willing to serve as a board reviewer for your journal. 
My CV is attached. 
Please let me know whether it is suitable. 
Best regards. 

Yours sincerely, 
..., ...
```
