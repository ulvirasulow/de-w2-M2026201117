import json
import pandas as pd
from common import *
from pandas_pipeline import run
from analytics import gap_days

def write_report():
    rev,j,c,logs=run()
    log=pd.DataFrame(logs,columns=['addım','əvvəl_sətir','sonra_sətir','təsir_edən_sətir','səbəb'])
    log.to_csv(ROOT/'cleaning_log.csv',index=False,encoding='utf-8-sig')
    pivot=rev.unstack(fill_value=0)/100
    pivot.to_csv(RESULTS/'revenue_pivot.csv',encoding='utf-8-sig')
    raw_o=pd.read_csv(ORDERS); raw_c=pd.read_json(CUSTOMERS,lines=True)
    d={r[0]:r[3] for r in logs}
    raw_missing=int((~raw_o.customer_id.isin(raw_c.customer_id)).sum())
    invalid_phone=int((~c.phone.str.fullmatch(r'994\d{9}')).sum())
    invalid_email=int((~c.email.dropna().str.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+')).sum())
    best_month=rev.groupby(level='month').sum().idxmax(); best_city=rev.groupby(level='city').sum().idxmax()
    best_pair=rev.idxmax(); gap=gap_days(j)
    lines=['# Həftə 2 — Hesabat','Tələbə: Ülvi Rəsulov | ID: M2026201117 | seed: 2026201117',
      f'\nMüştərilər: {len(raw_c)} → {len(c)}; sifarişlər: {len(raw_o)} → {len(j)} (join sonrası).',
      f'\nİlk üç şübhə: {raw_o.amount.isna().sum()} boş məbləğ, {raw_c.customer_id.duplicated().sum()} təkrar müştəri, {raw_o.order_id.duplicated().sum()} təkrar sifariş.',
      '\n## Altı keyfiyyət ölçüsü (ardıcıl təmizləmə mərhələsində)',
      f'- Tamlıq: {d["orders: missing amount"]} boş məbləğ silindi; {d["customers: email"]} boş email saxlanıldı.',
      f'- Unikallıq: {d["customers: duplicates"]} müştəri, {d["orders: duplicates"]} sifariş dublikatı silindi.',
      f'- Düzgünlük: {d["orders: negative amount"]} mənfi məbləğ silindi; telefon formatı yoxlaması: {invalid_phone} uyğunsuz; email formatı: {invalid_email} uyğunsuz (boşlar xaric).',
      f'- Ardıcıllıq: {d["customers: city"]} şəhər, {d["customers: phone"]} telefon, {d["orders: status"]} status standartlaşdırıldı.',
      f'- Vaxtında olma: {d["orders: date"]} 2026 xarici/yanlış tarix silindi (2026 hesabat dövrü fərziyyəsi).',
      f'- Dəqiqlik: {d["orders: outliers"]} IQR üst həddindən böyük məbləğ saxlanıldı; həqiqi məbləği təsdiqləyən xarici mənbə yoxdur.',
      f'\nJoin: xam datada {raw_missing} müştərisiz sifariş sətri; təmizləmədən sonra {d["join: orphan orders"]} silindi. many_to_one və indicator tətbiq edildi.',
      '\n## Analitika',f'- Tamamlanmış sifariş gəliri: {rev.sum()/100:.2f}.',f'- Ən gəlirli ay: {best_month}, {rev.groupby(level="month").sum().max()/100:.2f}.',f'- Ən gəlirli şəhər: {best_city}, {rev.groupby(level="city").sum().max()/100:.2f}.',f'- Ən gəlirli şəhər-ay: {best_pair[0]}, {best_pair[1]}, {rev.max()/100:.2f}.',f'- İlk iki sifariş arası median: {gap} gün (bütün etibarlı statuslar).', '- Pivot: results/revenue_pivot.csv.',
      '\n## Əlavə alətlər', '- sample(15, random_state=1) və describe(include="all") xam datanın müxtəlif dəyərlərini və paylanmasını göstərir; profile_data.py ilə icra edin.']
    b=RESULTS/'benchmark.json'
    if b.exists():
        m=json.loads(b.read_text()); lines+=['\n## Benchmark (3 ölçmə)',f'Pandas: {m["pandas_seconds"]:.6f} s; Polars: {m["polars_seconds"]:.6f} s; pandas/polars: {m["speedup"]:.2f}; nəticələr eynidir.', '\n```text\n'+(RESULTS/'polars_plan.txt').read_text()+'\n```']
    else: lines+=['\n## Benchmark','Yerli kompüterdə python src/benchmark.py icra edilməlidir; nəticə avtomatik əlavə olunacaq.']
    (ROOT/'REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    decisions=f'''# Qərarlar\n\n1. Boş məbləği sil: {d['orders: missing amount']} sətir. Sıfır/median doldurmaq rədd edildi, çünki satış dəyəri uydurular.\n2. Dublikatları sil: {d['customers: duplicates']} müştəri və {d['orders: duplicates']} sifariş. Saxlamaq gəliri şişirdə bilər.\n3. Outlier saxla: {d['orders: outliers']} IQR bayraqlı sətir. Silmək rədd edildi, çünki təsdiqlənmiş maksimum məbləğ yoxdur.\n4. Müştərisiz sifarişləri analitikadan çıxar: {d['join: orphan orders']} sətir. Saxta şəhər təyin etmək rədd edildi.\n5. 2026 xarici tarixləri çıxar: {d['orders: date']} sətir. 2027-ni daxil etmək rədd edildi, çünki hesabat dövrü 2026 qəbul olunub.\n6. Boş email saxla: {d['customers: email']} sətir. Uydurma email rədd edildi; gəlir üçün email lazım deyil.\n7. Mənfi məbləği sil: {d['orders: negative amount']} sətir. Mütləq qiymətə çevirmək rədd edildi, çünki satışın həqiqi dəyəri məlum deyil.\n'''
    (ROOT/'DECISIONS.md').write_text(decisions,encoding='utf-8')
    print(log.to_string(index=False)); print(pivot); print('\nMedian days:',gap); print('Final orders:',len(j)); print('Report written')
