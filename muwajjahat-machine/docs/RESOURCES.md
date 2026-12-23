# Kaynaklar / Resources

What was looked at while building v1.9 and v2.0, what each thing is good for here, and what nobody seems to have built yet. Checked on 23 December 2026.

**How far each item was checked.** *Used* means the program uses it and it was opened. *Seen in search* means only a search result was read, not the page or the article itself; check it before relying on the description.

## Texts / Metinler

| Resource | What it gives | Checked |
|---|---|---|
| [al-Maktaba al-Shāmila](https://shamela.ws), MCP server `https://mcp.shamela.ws` ([terms](https://shamela.ws/page/terms)) | Search and page text for the whole library, read-only, no key. Its category 13 (logic) holds only about a dozen books. Search results are for discovery: the terms ask you to open the page before quoting. | Used |
| [Ibn ʿArafa, *al-Mukhtaṣar fī al-Manṭiq*](https://shamela.ws/book/708) | Reports, rule by rule, who held what: Avicenna, Fakhr al-Dīn al-Rāzī, al-Khūnajī, Sirāj al-Dīn, Ibn Wāṣil, al-Kātibī. The source of `data/rule_quotes.json`. Its page numbers are the library's, not a printed edition's. | Used |
| [al-Khūnajī, *al-Jumal*](https://shamela.ws/book/719) | A short manual, also bundled as `khunaji_jumal.txt`. | Used |
| [Ibn Rushd, *al-Qiyās*](https://shamela.ws/book/9707) | His book on the *Prior Analytics*, a witness for the older school. The page scheme is the library's. | Found by the live search; not yet used |
| al-Āmidī [*Ghāyat al-Marām*](https://shamela.ws/book/6364), al-Rāzī [*Maʿālim*](https://shamela.ws/book/6372), al-Ghazālī [*Tahāfut*](https://shamela.ws/book/11055), al-Bāqillānī [*Tamhīd*](https://shamela.ws/book/6389) | Kalām quotations with printed page numbers. | Used |
| [*Taḥrīr al-Qawāʿid*, Princeton manuscript](https://digital-collections.princeton.edu/i/تحرير-القواعد-المنطقية-في-شرح/item/bc8e13d1-2d67-4856-bda8-e0028e48eed7/metadata) and [Penn copy of 1324](https://digitalcollections.library.upenn.edu/items/8d2f5633-e52f-4fe7-95fd-5dd1cb9b3de9) | Scans of one of the three core books. | Seen in search |
| [Tony Street's edition and translation of al-Kātibī's *Shamsiyya*](https://muse.jhu.edu/book/134168) (Library of Arabic Literature, 2024) | The best single source for checking the default column. | Seen in search |
| [OpenITI](https://openiti.github.io/documentation) | A large machine-readable corpus of premodern Arabic. Whether it holds *Taḥrīr* or *Tahdhīb* was not established. | Seen in search |

## Studies / Çalışmalar

All *seen in search* unless noted.

- Stanford Encyclopedia: [al-Khūnajī](https://plato.stanford.edu/entries/al-khunaji/), [Ibn Sīnā's Logic](https://plato.stanford.edu/entries/ibn-sina-logic/). The search result for the first says that on al-Fārābī's view of the subject the universal negative necessary proposition converts as necessary. The checker finds the same: that conversion is valid when "S" means what can be S, and only then.
- Khaled El-Rouayheb, [*The Development of Arabic Logic (1200–1800)*](https://schwabe.ch/memp2-development-of-arabic-logic), and an article on [subject generality and distribution](https://www.cambridge.org/core/journals/arabic-sciences-and-philosophy/article/abs/subject-generality-and-distribution-in-medieval-arabic-syllogistic/6AD161F0F2C2DB5ED78550801E4BC5F0).
- Wilfrid Hodges on [al-Fārābī and Aristotle's modal logic](https://philarchive.org/archive/HODROA-3), and on [Avicenna and the Barcan formulas](https://www.ebsco.com/articles/biography/4515b56c-cf47-5352-9d5a-3d8fceb482d8/how-did-avicenna-understand-the-barcan-formulas). His sentences quantify over things and times, close to this program's worlds and times.
- Saloua Chatti, [*Arabic Logic from al-Fārābī to Averroes*](https://www.springer.com/9783030274658), and [existential import in Avicenna's modal logic](https://resolve.cambridge.org/core/journals/arabic-sciences-and-philosophy/article/existential-import-in-avicennas-modal-logic/D47CB4ACB1E235C4306B9A4651EC5602).
- Paul Thom, [Logic and Metaphysics in Avicenna's Modal Syllogistic](https://rd.springer.com/chapter/10.1007/978-1-4020-8405-8_13).
- On disputation: [*ādāb al-baḥth* in later Islam](https://resolve.cambridge.org/core/journals/arabic-sciences-and-philosophy/article/abs/adab-albahth-waalmunazara-the-neglected-art-of-disputation-in-later-medieval-islam/332D116F597EE9A6EB3E1E05DAC62F79), and [Shahid Rahman's answers for the *munāẓara* project at İbn Haldun University](https://fs.ihu.edu.tr/siteler/munazara.ihu.edu.tr/6426dcc5c3ba6/files/answers-by-prof-rahman-pdf.pdf).

## Tools / Araçlar

All *seen in search*.

- Proof assistants: [Aristotle's assertoric syllogistic in Isabelle/HOL](https://isa-afp.org/entries/Aristotles_Assertoric_Syllogistic.html), and [computational hermeneutics](https://arxiv.org/pdf/1906.06582), which works on a reconstruction of an ontological argument.
- Arabic language tools: [CAMeL Tools](https://www.github.com/CAMeL-Lab/camel_tools) and a [BERT model for Classical Arabic](https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-ca).
- Retrieval and evaluation: [ArabicMTEB / Swan](https://arxiv.org/html/2411.01192v3), and [retrieval over classical Islamic books](https://arxiv.org/html/2509.23793v1).

## Gaps / Boşluklar

The searches turned up none of these. That is not proof that none exists.

1. **A machine-checked version of the later modal syllogistic.** Only the non-modal syllogistic of Aristotle was found. Since v2.0 this program proves or refutes each of its rules for models of every size with its own short prover (`universal_proof.py`), and Z3 gave the same answers. What is still missing is a proof inside Isabelle or Lean, whose small trusted core would also check the prover itself.
2. **A formal version of Avicenna's or the kalām proofs from the texts themselves.** Only reconstructions on paper were found.
3. **A program for *munāẓara* that keeps the traditional roles and moves.**
4. **An open, searchable text of *Taḥrīr* with printed page numbers.**

## Sıradaki işler / What to do next

1. Compare the default column with the *Shamsiyya* and *Taḥrīr* themselves. This needs a person with the books, or a scan placed in `sources/` and indexed with `index-books`.
2. Restate the definitions and the default column's rules in Isabelle or Lean. `prove --smt2` already writes each question in a form other provers read.
3. Decide the four descriptional modes in the Fārābī column. That needs a text saying how the description is read when the subject is only possible.
4. Replace the word-overlap search with a Classical Arabic model, as an optional download, and measure it on a fixed list of questions first.

## Şâmile'yi Claude'a bağlamak / Connecting Shamela to Claude

In Claude, open Customize → Connectors, add a custom connector, and give it the address `https://mcp.shamela.ws`.
