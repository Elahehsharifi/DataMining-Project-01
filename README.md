<div dir="rtl">

# خوشه‌بندی مبتنی بر چگالی (DBSCAN) روی داده‌ی عیوب ورق فولاد

**پروژه‌ی اول درس داده‌کاوی** | کارشناسی ارشد مهندسی صنایع، گرایش سیستم‌های تولید و خدمات، دانشگاه قم
**استاد درس:** دکتر مهدی رضایی | **دانشجو:** الهه شریفی | آذر ۱۴۰۵

</div>

<p align="center"><img src="figures/3d_density_landscape.png" width="520" alt="3D density landscape of the two-moons data"></p>

<div dir="rtl">

## خلاصه

این پروژه الگوریتم خوشه‌بندی مبتنی بر چگالی (DBSCAN) را از ایده تا اجرا بررسی می‌کند. الگوریتم اول روی داده‌ی مصنوعی Two Moons با K-Means مقایسه می‌شود و سپس روی داده‌ی واقعی ۱۹۴۱ ورق فولاد معیوب اجرا و تفسیر می‌شود.

**یافته‌ی اصلی:** DBSCAN بدون دیدن برچسب عیب‌ها، ۷ ورق غیرعادی (با عیب بسیار بزرگ و کشیده) و با eps کوچک‌تر یک زیرگروه ۱۳ ورقی را پیدا کرد که **هر ۱۳ ورق آن K_Scratch** است. نتیجه به‌شدت به پارامتر eps وابسته است.

## داده

داده‌ی [Steel Plates Faults](https://archive.ics.uci.edu/dataset/198/steel+plates+faults) از مخزن UCI (Buscema، Terzi و Tastle، ۲۰۱۰): ۱۹۴۱ ورق، ۲۷ ویژگی استخراج‌شده از تصویر عیب (موقعیت، اندازه، محیط، روشنایی و شاخص‌های شکل) و ۷ نوع عیب. داده‌ی گم‌شده ندارد. برچسب نوع عیب **در خوشه‌بندی استفاده نشده** و فقط بعد از اجرا برای سنجش نتیجه به کار رفته است.

## روش

1. حذف ۲ ستون دودویی نوع فولاد
2. استانداردسازی ۲۵ ویژگی عددی
3. کاهش ابعاد با تحلیل مؤلفه‌های اصلی (PCA) به ۵ مؤلفه (۷۱٫۶٪ واریانس)
4. انتخاب پارامتر: MinPts = ۲ × ۵ = ۱۰ و eps از نقطه‌ی زانوی نمودار k-distance (۲٫۸۷)
5. اجرای DBSCAN، تحلیل حساسیت با ۱۵ ترکیب پارامتر، و ارزیابی با Silhouette و شاخص رند تعدیل‌شده (ARI)
6. تحلیل تکمیلی: ویژگی‌های ورق‌های نویز، زیرگروه‌ها با eps کوچک‌تر و آزمون فوق‌هندسی

## نتایج کلیدی

| آزمایش | نتیجه |
|---|---|
| Two Moons: شاخص ARI نسبت به برچسب واقعی | DBSCAN: **۰٫۹۹۵** و K-Means: ۰٫۲۱۹ |
| ورق فولاد، eps = ۲٫۸۷ و MinPts = ۱۰ | ۱ خوشه؛ ۱۹۱۶ هسته، ۱۸ مرزی و **۷ نویز (۰٫۴٪)** |
| ویژگی ورق‌های نویز (نسبت میانه) | مساحت عیب ۶۹ برابر، محیط افقی ۲۷ برابر، شاخص مربعی بودن ۰٫۰۹ برابر |
| ورق فولاد، eps = ۱٫۷۲ | خوشه‌ی ۱۳ ورقی با **۱۰۰٪ K_Scratch** (احتمال تصادفی کمتر از یک در میلیارد) |
| ARI روی ورق فولاد | DBSCAN: حدود صفر و K-Means با ۷ خوشه: ۰٫۱۵۲ |

ARI نزدیک صفر به معنای نبود الگو نیست: ARI شاخصی کلی است و یک خوشه‌ی خالص ۱۳ ورقی کنار ۱۸۴۸ ورق مختلط آن را تکان نمی‌دهد. ARI ضعیف K-Means هم نشان می‌دهد انواع عیب در فضای ویژگی‌ها هم‌پوشانی شدید دارند.

</div>

<p align="center">
<img src="figures/two_moons_kmeans_vs_dbscan.png" width="640" alt="K-Means vs DBSCAN on two moons"><br>
<img src="figures/3d_sensitivity_noise.png" width="400" alt="Noise percentage for 15 parameter settings">
<img src="figures/3d_hidden_subgroup.png" width="430" alt="Fault types in the clusters found with eps 1.72">
</p>

<div dir="rtl">

## ساختار مخزن

| مسیر | محتوا |
|---|---|
| `notebooks/DBSCAN_Steel_Plates.ipynb` | نوت‌بوک کامل با توضیح فارسی، از مثال دستی تا تفسیر نهایی |
| `results/colab_run_output.html` | خروجی اجرای واقعی نوت‌بوک در Google Colab |
| `presentation/DBSCAN_Presentation.pptx` | ارائه‌ی ۱۴ اسلایدی (۱۵ دقیقه، فارسی) با یادداشت گوینده |
| `figures/` | نمودارهای اجرا و تصاویر سه‌بعدی |
| `scripts/render_3d_figures.py` | کد ساخت تصاویر سه‌بعدی |

## اجرا

**Google Colab:** نوت‌بوک را در Colab باز کنید و همه‌ی سلول‌ها را اجرا کنید (Runtime و سپس Run all). داده خودکار از UCI دانلود می‌شود.

**اجرای محلی:**

</div>

```bash
pip install -r requirements.txt
jupyter notebook notebooks/DBSCAN_Steel_Plates.ipynb
```

<div dir="rtl">

همه‌ی بخش‌های تصادفی با `random_state=42` ثابت شده‌اند تا نتایج تکرارپذیر باشند.

## محدودیت‌ها

- حساسیت شدید به eps: بسته به مقدار آن، از ۱ خوشه تا ۴ خوشه.
- چگالی ناهمگن: یک eps ثابت نمی‌تواند هم توده‌ی متراکم و هم زیرگروه‌های کم‌تراکم را ببیند؛ OPTICS و HDBSCAN برای این مشکل طراحی شده‌اند.
- ابعاد بالا: ۵ مؤلفه‌ی PCA فقط ۷۱٫۶٪ واریانس را حفظ کردند.
- همه‌ی یافته‌ها همبستگی‌اند و رابطه‌ی علّی را نشان نمی‌دهند؛ یافته‌ها برای کاربرد واقعی به تأیید کارشناس کنترل کیفیت نیاز دارند.

</div>

## English summary

DBSCAN was compared with K-Means on synthetic two-moons data (ARI 0.995 vs 0.219) and then applied, without labels, to the UCI Steel Plates Faults dataset (1,941 plates, 25 standardized features reduced to 5 PCA components, 71.6% variance). With MinPts = 10 and eps = 2.87 from the k-distance knee, DBSCAN found one dense cluster and 7 noise plates with very large, elongated defects. With eps = 1.72 it isolated a 13-plate cluster that is 100% K_Scratch. Results are highly sensitive to eps, which is the method's main limitation on data with uneven density.

## References

- Ester, M., Kriegel, H.-P., Sander, J., & Xu, X. (1996). A density-based algorithm for discovering clusters in large spatial databases with noise. *Proc. KDD-96*, 226–231.
- Schubert, E., Sander, J., Ester, M., Kriegel, H.-P., & Xu, X. (2017). DBSCAN revisited, revisited: Why and how you should (still) use DBSCAN. *ACM Transactions on Database Systems*, 42(3), 19:1–19:21.
- Ankerst, M., Breunig, M. M., Kriegel, H.-P., & Sander, J. (1999). OPTICS: Ordering points to identify the clustering structure. *Proc. ACM SIGMOD*.
- Campello, R. J. G. B., Moulavi, D., & Sander, J. (2013). Density-based clustering based on hierarchical density estimates. *Proc. PAKDD 2013*.
- Hubert, L., & Arabie, P. (1985). Comparing partitions. *Journal of Classification*, 2, 193–218.
- Buscema, M., Terzi, S., & Tastle, W. (2010). Steel Plates Faults [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5J88N
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.
