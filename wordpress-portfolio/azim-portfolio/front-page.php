<?php
/**
 * Home page — renders the content of the static front page (Pages → Home).
 *
 * @package azim-portfolio
 */

get_header();
?>

<main id="main" tabindex="-1">
<?php
/*
 * Safety net: if Settings → Reading still shows “Your latest posts”,
 * fall back to the story list instead of dumping post contents here.
 */
if ( is_home() ) {
	echo '</main>' . "\n";
	get_footer();
	return;
}
while ( have_posts() ) :
	the_post();
	the_content();
endwhile;
?>
</main>

<?php
get_footer();
