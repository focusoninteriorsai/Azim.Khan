<?php
if (!defined('ABSPATH')) exit;
function azim_portfolio_setup(){ add_theme_support('title-tag'); add_theme_support('post-thumbnails'); add_theme_support('html5',array('search-form','gallery','caption','style','script')); register_nav_menus(array('primary'=>'Primary menu')); }
add_action('after_setup_theme','azim_portfolio_setup');
function azim_portfolio_assets(){ wp_enqueue_style('azim-portfolio',get_stylesheet_uri(),array(), '1.0.0'); }
add_action('wp_enqueue_scripts','azim_portfolio_assets');
function azim_portfolio_projects(){return array(
 array('L&T Finance · Bengaluru','BFSI · Workplace, café & collaboration','ltfs-1/03.webp','A warm, energetic workplace with collaboration zones, café seating and a distinctive lounge.'),
 array('Schindler India','Engineering · Office, training & dining','schindler/09.webp','A bold workplace with a branded reception, training rooms, meeting spaces and dining.'),
 array('Pernod Ricard India · Dehradun','Workplace · Uttarakhand','pernod-ricard/05.webp','A considered office environment with aqua workstations, acoustic feature walls and meeting rooms.'),
 array('Bajaj Finance','Financial services · Workplace','bajaj/01.webp','A contemporary reception with a fluted timber feature wall and carefully detailed ceiling.'),
 array('Luminous · Haridwar','Industrial · Workplace','luminous/01.webp','Workplace and industrial environment delivered with a focus on function and finish.'),
 array('L&T Finance · Mahape','BFSI · Workplace','ltfs-2/01.webp','A modern financial-services workplace designed to support teams and daily operations.'),
 array('Ericsson · Ahmedabad','Technology · Workplace','luminous/01.webp','A technology workplace shaped around productive work and team collaboration.')
);}
