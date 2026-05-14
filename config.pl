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
$base_url = 'http://www.thornandoak.com/tarotread';
$script_url = $base_url .'/index.cgi';
$zoom_url = $base_url .'/zoom.pl';
$print_url = $base_url .'/print.pl';
$base_path = '/home/thorn/www/tarotread';
$img_url = "$base_url" . '/tdeck-small';
$side_url = "$base_url" . '/tdeck-small-side';
$data_path = "$base_path" . '/cards';
$sitename = "Thorn and Oak Tarot reading";
$bgcolor = "#ECECEC";
$bgimage = ""; # Leave blank for none.
@meanings = ('Question / Situation','Obstacles','Recent Past','Distant Past','Goal','Near Future','You','Influences','Hopes/Fears','Outcome');

sub header {
	my ($title) = @_;
	print "Content-type: text/html\n\n";
	print "<html><head><title>$sitename - $title</title></head>";
	print "<body bgcolor=\"$bgcolor\" ";
	if ($bgimage) { print "bgimage=\"$bgimage\"";};
	print ">";
}

sub footer {
	print "<div align=center><p>Millions of people are interested in the Tarot, the Tarot is an instrument that allows us direct access to knowledge stored in our subconscious.<br> It is the language of our intuition, premonitions and dreams.Our future lies in our deepest self. <br>When we consult the Tarot, it tells us about our
  feelings and worries and gives us answers in these areas and information about our hopes and wishes.
</p>Tarot Reading Sponsored by<a href=\"http://www.johnoverall.com/\">John Overall.com</a><br>
";
	print "</body></html>";
}

1;
