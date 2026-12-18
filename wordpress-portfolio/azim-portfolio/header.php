<?php
/**
 * Header: <head> essentials + top navigation + mobile menu.
 *
 * Navigation is edited here (and in footer.php for the footer links).
 * Each nav entry is array( URL path, Label ).
 *
 * @package azim-portfolio
 */

$ak_nav = ak_nav_items();
?>
<!doctype html>
<html <?php language_attributes(); ?>>
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<?php
/*
 * Meta description + Open Graph tags.
 * The description comes from the page/post "Excerpt" field (edit it on any page).
 */
$ak_desc = get_bloginfo( 'description' );
$ak_obj  = get_queried_object();
if ( $ak_obj && isset( $ak_obj->post_excerpt ) && '' !== trim( (string) $ak_obj->post_excerpt ) ) {
	$ak_desc = $ak_obj->post_excerpt;
}
$ak_title      = wp_get_document_title();
$ak_og_image   = get_template_directory_uri() . '/assets/images/azim-khan-og.jpg';
$ak_og_type    = 'website';
if ( is_front_page() || is_page( 'about' ) ) {
	$ak_og_type = 'profile';
} elseif ( is_single() ) {
	$ak_og_type = 'article';
}
?>
<meta name="description" content="<?php echo esc_attr( $ak_desc ); ?>">
<meta name="author" content="Azim Khan">
<meta name="theme-color" content="#111111">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="<?php echo esc_attr( $ak_og_type ); ?>">
<meta property="og:site_name" content="<?php bloginfo( 'name' ); ?>">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="<?php echo esc_attr( $ak_title ); ?>">
<meta property="og:description" content="<?php echo esc_attr( $ak_desc ); ?>">
<meta property="og:image" content="<?php echo esc_url( $ak_og_image ); ?>">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Azim Khan, Chief Executive Officer, FocusOn Interiors">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="<?php echo esc_attr( $ak_title ); ?>">
<meta name="twitter:description" content="<?php echo esc_attr( $ak_desc ); ?>">
<meta name="twitter:image" content="<?php echo esc_url( $ak_og_image ); ?>">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23111111'/%3E%3Crect x='1' y='1' width='62' height='62' rx='15' fill='none' stroke='%23333333' stroke-width='2'/%3E%3Ctext x='32' y='42' text-anchor='middle' font-family='Helvetica,Arial,sans-serif' font-size='25' font-weight='700' fill='%23F5F5F5'%3EA%3Ctspan fill='%23FF453A'%3EK%3C/tspan%3E%3C/text%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="<?php echo esc_url( get_template_directory_uri() . '/assets/images/apple-touch-icon.png' ); ?>">
<script>document.documentElement.classList.add('js');</script>
<?php if ( is_front_page() ) : ?>
<script>
/* Intro mode is decided before first paint: full on first visit and on every refresh,
   short on later in-session navigation, minimal for reduced-motion users. */
(function () {
  var mode = 'full';
  try {
    var nav = performance.getEntriesByType ? performance.getEntriesByType('navigation')[0] : null;
    var type = nav ? nav.type : (performance.navigation && performance.navigation.type === 1 ? 'reload' : 'navigate');
    if (sessionStorage.getItem('ak-intro-seen') === '1' && type !== 'reload') mode = 'quick';
    sessionStorage.setItem('ak-intro-seen', '1');
  } catch (e) {}
  try { if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) mode = 'reduced'; } catch (e) {}
  document.documentElement.setAttribute('data-intro', mode);
})();
</script>
<noscript><style>.intro{display:none!important}</style></noscript>
<?php endif; ?>
<noscript><style>.copy-btn{display:none!important}@media(max-width:1200px){.site-header{position:relative;height:auto;background:#111}.header-inner{height:auto;flex-wrap:wrap;gap:8px;padding-block:14px}.nav{display:flex!important;flex-basis:100%;flex-wrap:wrap;gap:0}.nav a{padding:8px 10px}.menu-toggle,.header-cta{display:none!important}}.photo-grid button,.g-item{pointer-events:none;cursor:default;aspect-ratio:auto!important}.photo-grid img,.g-item img{height:auto!important;max-height:none!important;object-fit:contain!important}.g-item .zoom{display:none}</style></noscript>
<?php wp_head(); ?>
<?php
/* Structured data (same as the original static pages). */
if ( is_front_page() ) : ?>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Azim Khan",
  "jobTitle": "Chief Executive Officer",
  "worksFor": { "@type": "Organization", "name": "FocusOn Interiors", "url": "https://focusoninteriors.com/" },
  "address": { "@type": "PostalAddress", "addressLocality": "New Delhi", "addressCountry": "IN" },
  "email": "mailto:kazim5942@gmail.com",
  "sameAs": [ "https://in.linkedin.com/in/azim-khan-1424561a9", "https://focusoninteriorsai.github.io/Azim.khan-VCard/" ]
}
</script>
<?php elseif ( is_page( 'about' ) ) : ?>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "mainEntity": {
    "@type": "Person",
    "name": "Azim Khan",
    "jobTitle": "Chief Executive Officer",
    "worksFor": { "@type": "Organization", "name": "FocusOn Interiors", "url": "https://focusoninteriors.com/" },
    "address": { "@type": "PostalAddress", "addressLocality": "New Delhi", "addressCountry": "IN" },
    "sameAs": [ "https://in.linkedin.com/in/azim-khan-1424561a9" ]
  }
}
</script>
<?php endif; ?>
</head>
<body<?php body_class(); ?>>
<?php wp_body_open(); ?>
<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header" id="top">
  <div class="container header-inner">
    <a class="brand" href="<?php echo esc_url( home_url( '/' ) ); ?>">
      <span class="brand-mark" aria-hidden="true">A<span>K</span></span>
      <span class="brand-text"><strong>Azim Khan</strong><small>CEO · FocusOn Interiors</small></span>
    </a>
    <nav class="nav" aria-label="Main navigation">
<?php foreach ( $ak_nav as $ak_item ) : ?>
      <a href="<?php echo esc_url( home_url( $ak_item[0] ) ); ?>"<?php echo ak_current_attr( $ak_item[0] ); ?>><?php echo esc_html( $ak_item[1] ); ?></a>
<?php endforeach; ?>
    </nav>
    <div class="header-actions">
      <a class="btn btn--primary btn--sm header-cta" href="<?php echo esc_url( home_url( '/contact/' ) ); ?>">Let’s talk <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M5 12h14"/><path d="m13 6 6 6-6 6"/></svg></a>
      <button class="menu-toggle" type="button" aria-label="Open navigation menu" aria-expanded="false" aria-controls="mobile-menu"><span></span><span></span></button>
    </div>
  </div>
</header>

<div class="mobile-menu" id="mobile-menu" aria-hidden="true" inert>
  <nav aria-label="Mobile navigation">
<?php foreach ( $ak_nav as $ak_i => $ak_item ) : ?>
    <a href="<?php echo esc_url( home_url( $ak_item[0] ) ); ?>" style="--i:<?php echo (int) $ak_i; ?>"<?php echo ak_current_attr( $ak_item[0] ); ?>><?php echo esc_html( $ak_item[1] ); ?><small><?php echo esc_html( str_pad( (string) ( $ak_i + 1 ), 2, '0', STR_PAD_LEFT ) ); ?></small></a>
<?php endforeach; ?>
  </nav>
  <div class="mobile-menu-foot">
    <a href="mailto:kazim5942@gmail.com">kazim5942@gmail.com</a>
    <a href="https://in.linkedin.com/in/azim-khan-1424561a9" target="_blank" rel="noopener noreferrer">LinkedIn — Azim Khan ↗</a>
  </div>
</div>
