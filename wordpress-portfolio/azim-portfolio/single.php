<?php
/**
 * Single blog post (Posts → Edit). The article layout lives inside the post
 * content itself, exactly as converted from the static site.
 *
 * @package azim-portfolio
 */

get_header();
?>

<main id="main" tabindex="-1">
<?php
while ( have_posts() ) :
	the_post();
	the_content();
endwhile;
?>
</main>

<?php
get_footer();
