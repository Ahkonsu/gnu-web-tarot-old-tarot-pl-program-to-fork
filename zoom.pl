#!/usr/bin/perl
####################################
#         gnu-web-tarot            #
#         Michael Tracey           #
####################################
#
#  zoom.pl, gives card analysis
#
##
#  OK, let's load some modules here.
#  IF your system doesn't have these,
#  something is Very wrong.
##

use CGI::Carp qw(fatalsToBrowser);
use CGI ':standard';
require "config.pl";

my ($query) = new CGI;
my (%params) = $query->param;
my($card) = param('card');
my($value) = param('value');
my(@text); my($line);


open (GRABTEXT, "$data_path/t$value.txt") || die "Unable to open text file $data_path/t$card.txt, $!";
@text = <GRABTEXT>;
close GRABTEXT;



print "Content-Type: text/html\n\n";
print "<table width=400><tr>";
print "\t<td valign=top><img src=\"$img_url/c$value.gif\"><p>";
print "[&nbsp;<a href=\"#\" onClick=\"window.close()\">Close this
window</a>&nbsp;]</td>";
print "\t<td>";
$text[0] = "<b>$text[0]</b>"; # bold the first line
foreach $line (@text){
	chomp $line;
	if ($line eq "") { $line = "<p>"; };
	print $line;
}
print "</td>";
print "</tr>";
print "</table>";
