<?php
/**
 * Footer: site footer, toast (contact copy feedback) and closing tags.
 * Footer links are edited here — keep them in sync with header.php.
 *
 * @package azim-portfolio
 */

$ak_nav = ak_nav_items();
?>
<footer class="site-footer">
    <div class="container">
      <div class="footer-top">
        <div class="footer-brand">
          <a class="brand" href="<?php echo esc_url( home_url( '/' ) ); ?>">
            <span class="brand-mark" aria-hidden="true">A<span>K</span></span>
            <span class="brand-text"><strong>Azim Khan</strong><small>CEO · FocusOn Interiors</small></span>
          </a>
          <p>Chief Executive Officer of FocusOn Interiors — a PAN-India design-and-build firm for workplaces and industrial environments. Based in New Delhi.</p>
          <div class="footer-social">
            <a href="https://in.linkedin.com/in/azim-khan-1424561a9" target="_blank" rel="noopener noreferrer" aria-label="Azim Khan on LinkedIn (opens in a new tab)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V16"/><path d="M8 7.6v.1"/><path d="M12 16v-3.2a2.3 2.3 0 0 1 4.6 0V16"/><path d="M12 10.5V16"/></svg></a>
            <a href="mailto:kazim5942@gmail.com" aria-label="Email Azim Khan"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg></a>
            <a href="https://focusoninteriors.com/" target="_blank" rel="noopener noreferrer" aria-label="FocusOn Interiors website (opens in a new tab)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18"/><path d="M12 3a14 14 0 0 0 0 18"/></svg></a>
          </div>
        </div>
        <nav class="footer-col" aria-label="Footer navigation">
          <h2>Explore</h2>
          <ul>
<?php foreach ( $ak_nav as $ak_item ) : ?>
            <li><a href="<?php echo esc_url( home_url( $ak_item[0] ) ); ?>"<?php echo ak_current_attr( $ak_item[0] ); ?>><?php echo esc_html( $ak_item[1] ); ?></a></li>
<?php endforeach; ?>
          </ul>
        </nav>
        <div class="footer-col">
          <h2>Connect</h2>
          <ul>
            <li><a href="mailto:kazim5942@gmail.com">kazim5942@gmail.com</a><span class="small">Direct email</span></li><li><a href="mailto:connect@azimkhan.me">connect@azimkhan.me</a><span class="small">Personal inbox</span></li>
            <li><a href="https://in.linkedin.com/in/azim-khan-1424561a9" target="_blank" rel="noopener noreferrer">linkedin.com/in/azim-khan-1424561a9 ↗</a><span class="small">LinkedIn</span></li>
            <li><a href="https://focusoninteriors.com/" target="_blank" rel="noopener noreferrer">focusoninteriors.com ↗</a><span class="small">FocusOn Interiors</span></li>
            <li><a href="tel:+919910565534">+91 9910565534</a><span class="small">Phone</span></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <p>© <span data-year>2026</span> Azim Khan. All rights reserved. Project photography © FocusOn Interiors.</p>
        <a class="to-top" href="#top">Back to top <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></a>
      </div>
    </div>
  </footer>
  <div class="toast" id="toast" role="status" aria-live="polite"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg><span></span></div>
<?php wp_footer(); ?>
</body>
</html>
