#!/usr/bin/perl
####################################
#         gnu-web-tarot            #
#         Michael Tracey           #
####################################

##
#  OK, let's load some modules here.
#  IF your system doesn't have these,
#  something is Very wrong.
##
use CGI qw(:standard);
require "config.pl";

&get_form_data;

##
#  Global Variables anyone?
##
my ($base_url) = 'http://www.thornandoak.com/cgi-bin';
my ($script_url) = $base_url .'/index.cgi';
my ($zoom_url) = $base_url .'/zoom.pl';
my ($print_url) = $base_url .'/print.pl';
my ($base_path) = '/home/thorn/public_html/cgi-bin/';
my ($img_url) = "$base_url" . '/tdeck-small'; 
my ($side_url) = "$base_url" . '/tdeck-small-side';
my ($data_path) = "$base_path" . '/cards';
my ($sitename) = "Thorn and Oak Tarot Reading";
my ($bgcolor) = "#ECECEC";
my ($bgimage) = ""; # Leave blank for none.
my (@meanings) = ('Question / Situation','Obstacles','Recent Past','Distant Past','Goal','Near Future','You','Influences','Hopes/Fears','Outcome');
##
#  OK, lets figure out what they are asking for
##

my ($current_card);
my (%placements);

srand();
&process;
exit;

sub header {
	my ($title) = @_;
	print "Content-type: text/html\n\n";
	print "<html><head><title>$sitename - $title</title></head>";
	print "<body bgcolor=\"$bgcolor\" ";
	if ($bgimage) { print "bgimage=\"$bgimage\"";};
	print ">";
}

sub footer {
	print "<div align=center>Maintained with <a href=\"http://www.wncmarket.com/michael/scripts/\">gnu-web-tarot</a>";
	print "</body></html>";
}

sub process {
	my ($x);
	&header("$sitename - Continuing");
	print qq~
	<script language="JavaScript"><!--
	function open_popup(page) { window.open(page,'Tarot','width=430,height=400,directories=no,location=no,menubar=no,scrollbars=yes,status=20,toolbars=no,resizable=yes');
	return false;
	}
	//--></script>
	~;
	my($key);
	my($card_number);
	my($chosen_card);
	my($temp_card);
	print qq~
	<script language="JavaScript">
	<!--
function MM_findObj(n, d) { //v3.6
  if(document.getElementById)return MZ_findObj(n);
  var p,i,x;  if(!d) d=document; if((p=n.indexOf("?"))>0&&parent.frames.length) {
    d=parent.frames[n.substring(p+1)].document; n=n.substring(0,p);}
  if(!(x=d[n])&&d.all) x=d.all[n]; for (i=0;!x&&i<d.forms.length;i++) x=d.forms[i][n];
  for(i=0;!x&&d.layers&&i<d.layers.length;i++) x=MM_findObj(n,d.layers[i].document); return x;
}

function MZ_findObj(n){ //v3.6
        var x,t; if((n.indexOf("?"))>0&&parent.frames.length){t=n.split("?");
        x=eval("parent.frames['"+t[1]+"'].document.getElementById('"+t[0]+"')");
        }else{x=document.getElementById(n)}return x;
}

function YY_TogLay(daLayer) { //v3.02
 //copyright (c)1998,2000 yaromat.com
  if (document.layers||document.all||document.getElementById){
     var yytl=MM_findObj(daLayer);
     if (document.layers){
       yytl.visibility=(yytl.visibility=="hide")?"show":"hide";
     }
     if (document.all||document.getElementById){
       yytl.style.visibility=(yytl.style.visibility=="hidden")?"visible":"hidden";
     }
  }
}
//-->
</script>
	~;
	
	for $key (keys %params){
		if ($key =~ m/[0-9]\.x/g) { ($chosen_card) = split(/\./, $key); }
		#print "Card: $chosen_card<br>\n"; #Debug Printing
	}
		print "<table width=600 cellspacing=10 cellpadding 10>\n";
		$temp_card = int(rand 77);
		until (&verify_unique("$temp_card")) {
			$temp_card = int(rand 77);
		}
		$params{"$chosen_card"} = $temp_card;
	print "<form action=\"$script_url\" method=\"POST\" name=\"main_form\">\n";
	for ($x=1;$x <= 10; $x++){
	 	if (!$params{"$x"}) {  $params{"$x"} = "back"; }
		else { 
		print "<input type=\"hidden\" name=\"$x\" value=\"";
		print $params{"$x"};
		print "\">\n";
		}
	}
	for ($x=1;$x <= 4; $x++){
		print "<tr>\n";
		if ($x eq 1){
			print "<td align=center colspan=3>";
			&instructions;
			print "</td>\n<td align=center>";
			&print_card('10');
			print "</td>\n";
		}
		elsif ($x eq 2){
			print "<td align=center>&nbsp;</td>\n<td align=center>";
			&print_card('5');
			print"</td>\n<td align=center>&nbsp;</td>\n<td align=center>";
			&print_card('9');
			print "</td>\n";
		}
		elsif ($x eq 3){
			print "<td align=center>";
			&print_card('4');
			print "</td>\n<td align=center>";
			&print_card('1');
			print "</td>\n<td align=center>";
			&print_card('6');
			print "</td>\n<td align=center>";
			&print_card('8');
			print "</td>\n";
		}
		elsif ($x eq 4){
			print "<td align=center>&nbsp;</td>\n<td align=center>";
			&print_card('3');
			print "</td><td align=center>&nbsp;</td>\n<td align=center>";
			&print_card('7');
			print "</td>\n";
		}
		print "</tr>\n";
	}
	print "</table>";
	print "</form>";
	&print_side;
	&footer;
}

sub print_card {
	my ($card_number) = @_;

	if ($params{"$card_number"} eq "back"){ 
		print "<input type=\"image\" name=\"$card_number\" value=\"";
		print $card_number;
		print "\" src=\"$img_url/back.gif\" border=0>"; 
	} 
	else {  
		print "<a href=\"\" ";
		print  "onClick=\"return open_popup('";
		print "$zoom_url?card=";
		print  $card_number;
		print "&value=";
		print $params{"$card_number"};
		print "')\">";
		print "<img src=\"$img_url/c" . $params{"$card_number"} . ".gif\" border=0></a>";
		}
		print "<br><b>";
		print $meanings[($card_number -1)];
		if ($card_number eq 1) { print "<br><a href=\"#TG\" onClick=\"YY_TogLay('Layer1')\">Obstacles</a>"; }
		print "</b>";
}

sub print_side {
	my ($x);
	print "\n<!-- Layer Data-->\n";
	if ($params{'2'} eq "back") {
	print "<div id=\"Layer1\" style=\"position:absolute;";
	print " width:100px; height:60px; z-index:1; left: 190px; top: 318px; visibility: visible\">";
	print "<form action=\"$script_url\" method=\"POST\" name=\"sub_form\">\n";
	for ($x=1;$x <= 10; $x++){
		if ($params{"$x"}) { 
		print "<input type=\"hidden\" name=\"$x\" value=\"" . $params{"$x"} . "\">\n";
		}
	}	
	print "<input type=\"image\" name=\"2\" value=\"2\" src=\"$side_url/back.gif\" width=\"100\" height=\"60\" border=\"0\"></form>";
	print "</div>";
	}
	else {
	print "<div id=\"Layer1\" style=\"position:absolute; width:100px; height:60px; z-index:1; left: 185px; top: 318px; visibility: visible\">";
	print "<a href=\"\" onClick=\"return open_popup('$zoom_url?card=2&value=$params{2}')\"><img src=\"$side_url/c$params{2}.gif\" border=0></a>";
	print "</div>";
	}
	print "\n<!-- END Layer Data-->\n";
}

sub get_form_data {
    my ($buffer) = ""; my ($pair); my ($name); my($value); my(@data); my(@a);
    read(STDIN, $buffer, $ENV{'CONTENT_LENGTH'});
    my (@pairs)=split(/&/,$buffer);
    foreach $pair (@pairs)
    {
	@a = split(/=/,$pair);
	$name=$a[0];
	$value=$a[1];
	$value =~ s/\+/ /g;
	$value =~ s/%([a-fA-F0-9][a-fA-F0-9])/pack("C", hex($1))/eg;
	$value =~ s/~!/ ~!/g;
	$value =~ s/\cM\n*/\n/g;
	$value =~ s/\s+/ /g;
	$value =~ s/[\n\r]/ /sg;  #remove \n
	$value =~ s/\[\]//g;  #remove []
	$value =~ s/\|//g;  #remove |
	push (@data,$name);
	push (@data, $value);
    }
    %params=@data;
    %params;
    return %params;
}

sub instructions {
	my ($print_string, $key);
	for $key (keys %params) {
		if (($params{"$key"} ne "back") and !($key =~ m/[a-zA-Z]/g)) {
			$print_string .= "$key=$params{$key}&";
		}
	}
	$print_string =~ s/&$//;
	print qq~
	<h3>$sitename</h3>
	<b>Instructions:</b><br>
	<i>Click on the cards to flip them over,<br>Click again to get your interpetation.</i>
	<p><a href="$script_url">Redeal</a>
	<br><a href="$print_url?$print_string">Printable report</a>
	~;
}
sub verify_unique {
	my($chosen_card) = @_;
	my($key);
	foreach $key (keys %params) {
		if ($params{"$key"} eq $chosen_card) {
			return 0;
		}
	}
	return 1;
}
