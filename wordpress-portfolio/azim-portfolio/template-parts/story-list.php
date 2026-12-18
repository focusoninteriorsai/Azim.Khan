<?php
/**
 * Story cards — latest posts (used by index.php and page-blog.php).
 *
 * @package azim-portfolio
 */

$ak_posts = new WP_Query(
	array(
		'post_type'      => 'post',
		'post_status'    => 'publish',
		'posts_per_page' => 12,
	)
);
?>

  <section class="section section--tight" aria-labelledby="story-list-title">
    <div class="container">
      <div class="media-heading">
        <div><p class="eyebrow">The journal</p><h2 id="story-list-title">Latest <span>stories.</span></h2></div>
        <p>Published writing on Azim Khan and FocusOn Interiors, each linking to its original source.</p>
      </div>
      <div class="story-index" aria-label="Stories">
<?php
if ( $ak_posts->have_posts() ) :
	$ak_i = 0;
	while ( $ak_posts->have_posts() ) :
		$ak_posts->the_post();
		$ak_i++;

		// Card image: featured image, else the first image inside the post, else the site preview image.
		$ak_img = '';
		if ( has_post_thumbnail() ) {
			$ak_img = get_the_post_thumbnail( get_the_ID(), 'full', array( 'loading' => 'lazy', 'decoding' => 'async' ) );
		} else {
			$ak_src = '';
			if ( preg_match( '/<img[^>]*\bsrc="([^"]+)"/', get_the_content(), $ak_m ) ) {
				$ak_src = $ak_m[1];
			}
			if ( ! $ak_src ) {
				$ak_src = get_template_directory_uri() . '/assets/images/azim-khan-og.jpg';
			}
			$ak_img = '<img src="' . esc_url( $ak_src ) . '" width="1672" height="941" alt="" loading="lazy" decoding="async">';
		}
?>
        <a href="<?php the_permalink(); ?>">
          <?php echo $ak_img; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped ?>
          <span class="story-card__body">
            <span class="story-card__meta"><?php echo esc_html( str_pad( (string) $ak_i, 2, '0', STR_PAD_LEFT ) . ' / ' . get_the_date( 'j F Y' ) ); ?></span>
            <strong><?php the_title(); ?></strong>
            <small><?php echo esc_html( wp_trim_words( get_the_excerpt(), 12 ) ); ?></small>
            <span class="story-card__read">Read the story <span aria-hidden="true">→</span></span>
          </span>
        </a>
<?php
	endwhile;
	wp_reset_postdata();
else :
?>
        <p>No stories published yet.</p>
<?php endif; ?>
      </div>
    </div>
  </section>
