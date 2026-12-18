<?php
/**
 * Template Name: Journal (post list)
 *
 * Page template for the /blog/ page — shows the latest posts as cards.
 *
 * @package azim-portfolio
 */

get_header();
?>

<main id="main" tabindex="-1">
<?php
while ( have_posts() ) :
	the_post();
?>
  <section class="page-hero" aria-labelledby="page-title">
    <div class="container">
      <nav class="crumbs hero-fade" aria-label="Breadcrumb"><a href="<?php echo esc_url( home_url( '/' ) ); ?>">Home</a><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="m9 5 7 7-7 7"/></svg><span aria-current="page"><?php the_title(); ?></span></nav>
      <p class="eyebrow hero-fade" style="--d:.05s">The media journal</p>
      <h1 class="h1" id="page-title"><span class="reveal-line"><span style="--d:.1s"><?php the_title(); ?></span></span></h1>
      <p class="lead hero-fade" style="--d:.4s"><?php echo esc_html( get_the_excerpt() ? get_the_excerpt() : 'Source-based writing on leadership, client relationships and execution at FocusOn Interiors.' ); ?></p>
    </div>
  </section>
<?php
endwhile;
?>

  <?php get_template_part( 'template-parts/story-list' ); ?>
</main>

<?php
get_footer();
