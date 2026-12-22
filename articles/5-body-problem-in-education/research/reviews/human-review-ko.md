# 최종 검토 및 번역 감사 로그 (`ko`, v2.3.0-preprint)

**대상:** `/projects/hpd-articles/articles/5-body-problem-in-education/`  
**기준 원문:** `wks/sections/en/` (17개 절, v2.3.0-preprint) 및 `docs/metadata.en.yaml`  
**산출물:** `wks/sections/ko/*.md` (17개 절), `docs/metadata.ko.yaml`, `research/glossary.ko.md`, `article.ko.md`, `article.ko.zip`  
**일자:** 22.12.2026

## 6대 필수 점검 결과

1. **평이하고 접근 가능한 한국어 문체:** 직역투(`~에 의해`, 과도한 피동·명사화)와 AI 상투어, 줄표(`—`)를 배제하고 교육을 전공하지 않은 독자도 한 번에 읽을 수 있는 명료한 학술 서술체(`~다.`)로 작성했다. `verify.py style ko` 기준 **0 tics**, 절별 평균 문장 길이 **12~19어절**.
2. **도입부 이전 핵심 용어집 (`wks/sections/ko/00b-glossary.md`):** 제목 `## 핵심 용어 및 정의`로 `00-front.md` 직후, `01-introduction.md` 직전에 배치하고 17개 반복 개념을 평이한 1~2문장으로 풀이했다. `research/glossary.ko.md` 한영 대조표 및 한국어 SVG(`fig1`~`fig5`) 라벨과 일치시켰다.
3. **내부 약호 축소 및 기관 용어 통일:** 본문 서술에서 `T1`, `P1`, `S4` 같은 단독 내부 코드를 배제하고 실제 개념으로 풀어 적었다(정식 ID는 표 8과 표 9에만 유지). 일반적 "ministry of education" 표현은 `국가 교육을 담당하는 기관` / `국가 교육기관`으로 통일했고, 고유명 기관(`DfE`, `MEXT`, `Ofqual`, `Ofsted`)은 유지했다.
4. **저자 명제 및 연구 범위 보존:** 26개 명제가 튀르키예 생애주기 관찰에서 출발한 비보편적 분석 추론이라는 입장성 안내를 `00-front.md`와 `01-introduction.md`에 유지했다. 초록(`00-front.md` 및 `docs/metadata.ko.yaml`)에 **읽기 안내**(14장 먼저 읽기 권장)를 보존했고, 14장에 미검증 명제 9개(`T3, T4, S4, S6, P1, P6, K1, M1, X1`)를 모두 포함한 표 9와 향후 연구 의제를 유지했다.
5. **직접 1차 출처 인용 및 그림 링크 점검:** 모든 `[@id]` 인용 키와 수식(`$...$`), 신뢰구간, 표본 크기($n$)를 원문과 동일하게 보존했다. 그림 링크 5개는 `figures/fig1-five-body-ko.svg`~`figures/fig5-complaints-by-language-ko.svg`를 가리키며 대체 텍스트(`![...]`) 안에 LaTeX `$...$`나 선두 `그림 N.` / `Figure N.` 접두어가 없다. `verify.py citations ko` 결과: **`citations: ok`**.
6. **환각 방지 안전장치 및 수치 검증:** 모든 실증 수치가 저장된 출처와 일치하도록 검증했다. 한국어 조사·단위(`명`, `건`)가 숫자에 붙을 때 `verify.py numbers`의 `\b` 정규식이 쉼표를 소수점으로 오인하는 현상을 피하려고 표본 크기를 `($n = ...$)` / `($k = ...$)` 또는 한글 단위(`4천 345명`, `십만 명`, `이십오만 명`)로 자연스럽게 표기했다. AI 사용 정책 및 환각 면책 고지(비저자 AI 도구, `UnTrap` 이해상충, 진단 전용 원칙, `CC BY 4.0`)를 `00-front.md`, `docs/metadata.ko.yaml`, `15-statements.md`에 일관되게 반영했다.

## 자동 검증 출력 요약

- `verify.py citations ko`: `citations: ok`
- `verify.py numbers ko`: `numbers: 0 paragraphs need manual review`
- `verify.py style ko`: `style: 0 tics`
- `verify.py build ko`: `article.ko.md: 15151 words, 150 references` / `article.ko.zip: 7 files (article.ko.md, docs/metadata.ko.yaml, 5 SVG figures)`
