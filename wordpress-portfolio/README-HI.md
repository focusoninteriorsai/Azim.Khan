# Azim Khan WordPress Portfolio — Hostinger Install

यह मौजूदा static project से अलग, एक standalone WordPress theme है। मूल project की किसी file को बदला नहीं गया है। Theme में responsive portfolio homepage और आवश्यक optimized photos/logos शामिल हैं।

## Hostinger पर install
1. Hostinger hPanel में WordPress install करें और WordPress Admin में login करें।
2. **Appearance → Themes → Add New Theme → Upload Theme** खोलें।
3. `azim-portfolio-theme.zip` चुनकर **Install Now → Activate** करें।
4. **Settings → Reading** में Homepage displays को **A static page** पर सेट कर सकते हैं; यदि आपकी साइट में कोई published page उपलब्ध हो तो उसे Homepage चुनें। Theme का front-page template homepage पर स्वतः लागू होगा।
5. **Settings → General** में Site Title/Tagline जांचें। ईमेल व LinkedIn लिंक बदलने हों तो theme के `front-page.php`, `header.php`, `footer.php` में edit करें।

अगर hPanel में पहले से WordPress install नहीं है, पहले Hostinger की WordPress setup सुविधा से website बनाएं; zip को public_html में extract करना WordPress theme installation का विकल्प नहीं है।

## Theme files
- `azim-portfolio-theme.zip` — WordPress Admin में upload करने के लिए तैयार theme.
- `azim-portfolio/` — उसी theme का readable source.

Portfolio के project cards और images इसी theme में रखे हैं। यह अलग theme install करता है; मौजूदा site को overwrite या migrate नहीं करता। Theme activation मौजूदा WordPress content को delete नहीं करती।
