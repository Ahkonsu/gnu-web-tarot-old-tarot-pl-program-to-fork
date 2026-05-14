####################################
#         gnu-web-tarot            #
#         Michael Tracey           #
####################################

##
#  OK, let's load some modules here.
#  IF your system doesn't have these,
#  something is Very wrong.
##
##
#  Global Variables anyone?
##
$base_url = 'http://www.thornandoak.com/cgi-bin';
$script_url = $base_url .'/index.cgi';
$zoom_url = $base_url .'/zoom.pl';
$print_url = $base_url .'/print.pl';
$base_path = '/home/thorn/public_html/cgi-bin/';
$img_url = "$base_url" . '/tdeck-small';
$side_url = "$base_url" . '/tdeck-small-side';
$data_path = "$base_path" . '/cards';
$sitename = "Thorn & Oak Tarot reading";
$bgcolor = "#28A8CD";
$bgimage = ""; # Leave blank for none.
@meanings = ('Question / Situation','Obstacles','Recent Past','Distant Past','Goal','Near Future','You','Influences','Hopes/Fears','Outcome');

sub header {
	my ($title) = @_;
	print "Content-type: text/html\n\n";
	print "<head><title>$sitename - $title</title></head>";
	print "";
}

sub footer {
	print "<div align=center>This reading brought to you by <a href=\"http://www.smartbomb.ca/\">Smart Bomb Enterprises</a>";
	print "</div>";
}

1;