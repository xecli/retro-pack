/*
  _____  ______ _______ _____   ____    
 |  __ \|  ____|__   __|  __ \ / __ \   
 | |__) | |__     | |  | |__) | |  | |  
 |  _  /|  __|    | |  |  _  /| |  | |  
 | | \ \| |____   | |  | | \ \| |__| |  
 |_|__\_\______|__| | /|_| _\_\\____/__                   
 | '_ \ / _` |/ __| |/ / _` |/ _` |/ _ \
 | |_) | (_| | (__|   < (_| | (_| |  __/
 | .__/ \__,_|\___|_|\_\__,_|\__, |\___|
 | |                          __/ |     
 |_|                         |___/   

Version: 1.0.1
Date: June 5, 2022
Compatibility: Modern Warfare 3
*/

#include maps\mp\_utility;
#include common_scripts\utility;
#include maps\mp\gametypes\_hud_util;

init() {}

getName()
{
	nT=getSubStr(self.name,0,self.name.size);
	for(i=0;i<nT.size;i++)
	{
		if(nT[i]=="]")
			break;
	}
	if(nT.size!=i)
		nT=getSubStr(nT,i+1,nT.size);
	return nT;
}

changeTheme( color )
{
    self.hud.title.glowColor = color;
    self.hud.title fadeOverTime(3);

    self.hud.leftBar.color = color;
    self.hud.leftBar fadeOverTime(3);

    self.hud.rightBar.color = color;
    self.hud.rightBar fadeOverTime(3);

    self.hud.topBar.color = color;
    self.hud.topBar fadeOverTime(3);

    self.hud.topSeparator.color = color;
    self.hud.topSeparator fadeOverTime(3);

    self.hud.bottomSeparator.color = color;
    self.hud.bottomSeparator fadeOverTime(3);

    self.hud.bottomBar.color = color;
    self.hud.bottomBar fadeOverTime(3);

    self.hud.scroller.color = color;
    self.hud.scroller fadeOverTime(3);
    
    self.theme = color;
}

// port: menu size on the console (CX-110). The PC sizes (rows at font scale 0.65) are too small on a TV, and the
// console's fonts draw smaller than the PC's. Every font scale, size and position of the menu goes through these
// helpers: positions are given in PC layout units and multiplied by rpHudScale() around the middle of the menu box
// and the status box together (x 77.5, y -83), which is put 20 right of and 12 below the middle of the screen.
// At 1.5 the rows are at font scale 0.975, and the menu spans x -179 to 219 and y -110 to 86: below the objective
// text at the top, right of the minimap and above the ammo counter, inside the title-safe area of a 720p screen.
// Change the number in rpHudScale() to make it all larger or smaller.
rpHudScale()
{
    return 1.5;
}

rpX( x )
{
    return ( x - 77.5 ) * rpHudScale() + 20;
}

rpY( y )
{
    return ( y + 83 ) * rpHudScale() - 12;
}

rpZ( v )
{
    return v * rpHudScale();
}

createTextElem(font, fontscale, align, relative, x, y, sort, color, alpha, glowColor, glowAlpha, text)
{
    fontElem = CreateFontString( font, rpZ( fontscale ) ); // port: scaled (rpHudScale)
    fontElem setPoint( align, relative, rpX( x ), rpY( y ) );
    fontElem.sort = sort;
    fontElem.type = "text";
    fontElem setText(text);
    fontElem.color = color;
    fontElem.alpha = alpha;
    fontElem.glowColor = glowColor;
    fontElem.glowAlpha = glowAlpha;
    fontElem.hideWhenInMenu = true;
    return fontElem;
}

moveElementY(y, time)
{
	self moveOverTime(time);
	self.y = y;
	wait time;
}

moveElementX(x, time)
{
	self moveOverTime(time);
	self.x = x;
	wait time;
}

createBarElem(align, relative, x, y, width, height, color, alpha, sort, shader)
{
    barElemBG = newClientHudElem( self );
    barElemBG.elemType = "bar";
    if ( !level._id_26CC )
    {
        barElemBG.x = -2;
        barElemBG.y = -2;
    }
    width = int( rpZ( width ) ); // port: scaled (rpHudScale)
    height = int( rpZ( height ) );
    barElemBG.width = width;
    barElemBG.height = height;
    barElemBG.align = align;
    barElemBG.relative = relative;
    barElemBG.xOffset = 0;
    barElemBG.yOffset = 0;
    barElemBG._id_0592 = [];
    barElemBG.color = color;
    barElemBG.alpha = alpha;
    barElemBG setShader( shader, width , height );
    barElemBG._id_162B = false;
    barElemBG.sort = sort;
    barElemBG setPoint(align, relative, rpX( x ), rpY( y ));
    return barElemBG;
}

abortForfeit()
{
    self endon("disconnect");
    for(;;)
    {
        if(isDefined(level._id_2EE5) && level._id_2EE5 == true)
            level notify("abort_forfeit");

        wait .1;
    }
}

vector_scale(vec, scale)
{
	vec = (vec[0] * scale, vec[1] * scale, vec[2] * scale);
	return vec;
}

getOtherTeam(team)
{
	if ( team == "axis" )
		return "allies";
	else if ( team == "allies" )
		return "axis";
	else
		return "none";
}

toYou(player)
{
	player setOrigin(self.origin);
	if(player.pers["team"] == self.pers["team"])
	{
		if (isRetroBot( player ))
		{
			player.pers["friendlybotorigin"] = player.origin;
			player.pers["friendlybotangles"] = player.angles;
			player.pers["friendlybotspotstatus"] = "saved";
		}
	}
	else if(player.pers["team"] != self.pers["team"])
	{
		if (isRetroBot( player ))
		{
			player.pers["enemybotorigin"] = player.origin;
			player.pers["enemybotangles"] = player.angles;
			player.pers["enemybotspotstatus"] = "saved";
		}
	}
	self iprintln(player + " has been teleported to you");
	player iprintln("^1" + self + " has teleported you");
}

toCross(player)
{
	forward = self getTagOrigin("j_head");
	end = vectorScale(anglestoforward(self getPlayerAngles()), 1000000);
	Location = BulletTrace( forward, end, false, self )["position"];
	player setOrigin(Location);
	if(player.pers["team"] == self.pers["team"])
	{
		if (isRetroBot( player ))
		{
			player.pers["friendlybotorigin"] = player.origin;
			player.pers["friendlybotangles"] = player.angles;
			player.pers["friendlybotspotstatus"] = "saved";
		}
	}
	else if(player.pers["team"] != self.pers["team"])
	{
		if (isRetroBot( player ))
		{
			player.pers["enemybotorigin"] = player.origin;
			player.pers["enemybotangles"] = player.angles;
			player.pers["enemybotspotstatus"] = "saved";
		}
	}
	self iprintln(player + " has been teleported to your crosshairs");
	player iprintln("^1" + self + " has teleported you");
}

vectorScale( vector, scale ) //vector
{
	return ( vector[0] * scale, vector[1] * scale, vector[2] * scale );
}


toKill(p)
{
	p suicide();
	self iPrintln("^7" + p.name + " ^1Killed");
	p iprintln("^1" + self.name + " has killed you"); // port: was self (the player, not the name)
}

toKick(p)
{
	kick(p getEntityNumber());
	self iPrintln("^7" + p.name + " ^1Kicked");
}

toStance(p)
{
	if (isRetroBot( p ))
	{
		p freezeControls(true);
	}
    if(p.Stance == "Stand")
    {
        p.Stance = "Crouch";
		p SetStance( "crouch" );
    }
    else if(p.Stance == "Crouch")
    {
		p.Stance = "Prone";
		p SetStance( "prone" );
    }
	else if(p.Stance == "Prone")
    {
		p.Stance = "Stand";
		p SetStance( "stand" );
    }
	self iprintln(p + "'s stance has changed to: ^2" + p.Stance);
	p iprintln("^1" + self + " has changed your stance");
}

// port: bots on the console have no "bot" in their player id, which the PC script checked. Retro Pack's own bots
// and Bot Warfare's carry a mark in pers[] instead.
isRetroBot( p )
{
	if ( !isDefined( p ) || !isDefined( p.pers ) )
		return false;
	return ( isDefined( p.pers["isBot"] ) && p.pers["isBot"] ) || ( isDefined( p.pers["isBotWarfare"] ) && p.pers["isBotWarfare"] ) || ( isDefined( p.pers["isBotDumb"] ) && p.pers["isBotDumb"] );
}

// port: notifyOnPlayerCommand once per notify and command for each player. The PC script called it again on every
// press inside its bind loops; this keeps a single registration.
rpBind( name, command )
{
	if ( !isDefined( self.rp_binds ) )
		self.rp_binds = [];
	key = name + "|" + command;
	if ( isDefined( self.rp_binds[key] ) )
		return;
	self.rp_binds[key] = true;
	self notifyOnPlayerCommand( name, command );
}

// port: cmdexec of CodXe IW5 is script function 0x9C; gsc-tool has no name for it.
cmdexec( command )
{
	return _func_09C( command );
}

// port: the CFG binds run console commands with cmdexec. On the console those commands act on the host's own
// controls, so only the host can use them, and an empty script slot does nothing.
rpCfgExec( script )
{
	if ( !self ishost() )
	{
		self iPrintln("^1CFG scripts work only for the host");
		return;
	}
	if ( !isDefined( script ) || script == "" )
	{
		self iPrintln("^1This CFG script slot is empty");
		return;
	}
	cmdexec( script );
}
