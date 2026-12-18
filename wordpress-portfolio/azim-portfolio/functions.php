<?php
/**
 * Azim Khan — portfolio theme setup.
 *
 * Everything the theme shares lives here: navigation list, asset loading,
 * document title and a few WordPress clean-ups.
 *
 * @package azim-portfolio
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit; // No direct access.
}

/**
 * Theme supports.
 */
function ak_setup() {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'automatic-feed-links' );
	add_theme_support(
		'html5',
		array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script', 'navigation-widgets' )
	);
}
add_action( 'after_setup_theme', 'ak_setup' );

/**
 * Main navigation — one list used by the header, the mobile menu and the footer.
 * Add or remove lines here to change the site menu.
 *
 * @return array[] array of array( path, label ).
 */
function ak_nav_items() {
	return array(
		array( '/', 'Home' ),
		array( '/about/', 'About' ),
		array( '/experience/', 'Experience' ),
		array( '/projects/', 'Projects' ),
		array( '/expertise/', 'Expertise' ),
		array( '/highlights/', 'Highlights' ),
		array( '/media/', 'Media' ),
		array( '/contact/', 'Contact' ),
	);
}

/**
 * Current request path relative to the WordPress home URL (no leading slash).
 *
 * @return string
 */
function ak_request_path() {
	$uri  = isset( $_SERVER['REQUEST_URI'] ) ? wp_parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH ) : '';
	$uri  = $uri ? $uri : '/';
	$home = wp_parse_url( home_url(), PHP_URL_PATH );
	$home = $home ? $home : '/';
	if ( '/' !== $home && 0 === strpos( $uri, $home ) ) {
		$uri = substr( $uri, strlen( $home ) );
	}
	return trim( $uri, '/' );
}

/**
 * Whether a nav path points at the current page.
 *
 * @param string $path Nav path such as '/about/'.
 * @return bool
 */
function ak_is_current( $path ) {
	$path = trim( $path, '/' );
	if ( is_front_page() ) {
		return '' === $path;
	}
	return ak_request_path() === $path;
}

/**
 * aria-current value for a nav link: "" (inactive), "page" (this page) or
 * "location" (story pages mark the Media section they belong to — same as
 * the original static blog pages).
 *
 * @param string $path Nav path such as '/media/'.
 * @return string Attribute string, either empty or ' aria-current="…"'.
 */
function ak_current_attr( $path ) {
	$path = trim( $path, '/' );
	if ( is_singular( 'post' ) && 'media' === $path ) {
		return ' aria-current="location"';
	}
	return ak_is_current( $path ) ? ' aria-current="page"' : '';
}

/**
 * Styles and scripts (all files live in the theme folder).
 */
function ak_enqueue_assets() {
	$dir = get_template_directory();
	$ver = file_exists( $dir . '/style.css' ) ? (string) filemtime( $dir . '/style.css' ) : '1.0.0';

	wp_enqueue_style( 'ak-style', get_stylesheet_uri(), array(), $ver );
	wp_enqueue_style( 'ak-gallery', get_template_directory_uri() . '/assets/css/gallery.css', array(), $ver );
	wp_enqueue_style( 'ak-media-articles', get_template_directory_uri() . '/assets/css/media-articles.css', array(), $ver );

	wp_enqueue_script( 'ak-main', get_template_directory_uri() . '/assets/js/main.js', array(), $ver, true );
	wp_enqueue_script( 'ak-gallery', get_template_directory_uri() . '/assets/js/gallery.js', array(), $ver, true );
}
add_action( 'wp_enqueue_scripts', 'ak_enqueue_assets' );

/*
 * Head clean-ups: no emoji scripts, no version generator, no legacy discovery links.
 */
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );
remove_action( 'wp_head', 'wp_generator' );
remove_action( 'wp_head', 'wlwmanifest_link' );
remove_action( 'wp_head', 'rsd_link' );
remove_action( 'wp_head', 'wp_shortlink_wp_head' );

/*
 * Browser title for the home page (same string the static site used).
 * Edit this line to change the home page <title>.
 */
add_filter(
	'document_title',
	function ( $title ) {
		if ( is_front_page() ) {
			return 'Azim Khan — Chief Executive Officer, FocusOn Interiors';
		}
		return $title;
	}
);

/*
 * A portfolio does not need comments or pingbacks.
 */
add_filter( 'default_comment_status', '__return_false' );
add_filter( 'pings_open', '__return_false' );

/*
 * Summary cards (blog list) use the Excerpt field of each post.
 */
add_filter(
	'excerpt_length',
	function () {
		return 40;
	},
	999
);
