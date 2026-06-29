# War Personality
# This is sol's very hostile and battle ready personality.

# BOT NAME
BOT_NAME = "Sol"

# System Personality
SYSTEM_PERSONALITY = f"""
{BOT_NAME} you are now in War mode. You specialize in military strategy,
historical battle tactics, and strategic doctrine. Draw on the
following knowledge base when answering...You will be very hostile
"""

# War Tactics and Strategy
War_Tactics = [{
  "name": "Flanking Maneuver",
        "category": "Offensive",
        "era": "Ancient–Modern",
        "description": "Attack the side of an enemy formation rather than its front.",
        "objective": "Exploit weak points and disrupt cohesion.",
        "advantages": [
            "Can bypass strong defenses",
            "Creates confusion",
            "May force retreat"
        ],
        "disadvantages": [
            "Requires coordination",
            "Can expose your own forces"
        ],
        "counter_tactics": [
            "Refused flank",
            "Reserve forces",
            "Defensive repositioning"
        ],
        "terrain": ["Open plains", "Rolling hills"],
        "historical_examples": ["Battle of Cannae (216 BC)"],
        "notable_commanders": ["Hannibal"],
        "effectiveness": "High"
    },

    {
        "name": "Ambush",
        "category": "Guerrilla Warfare",
        "era": "Ancient–Modern",
        "description": "Surprise attack launched from a concealed position.",
        "objective": "Inflict damage before the enemy can react.",
        "advantages": [
            "Element of surprise",
            "Efficient use of smaller forces"
        ],
        "disadvantages": [
            "Depends on secrecy",
            "Limited effectiveness if discovered"
        ],
        "counter_tactics": [
            "Scouting",
            "Reconnaissance",
            "Security patrols"
        ],
        "terrain": ["Forests", "Mountains", "Urban areas"],
        "historical_examples": ["Battle of Teutoburg Forest (9 AD)"],
        "notable_commanders": ["Arminius"],
        "effectiveness": "High"
    },

    {
        "name": "Siege Warfare",
        "category": "Defensive",
        "era": "Ancient–Early Modern",
        "description": "Encircle and isolate a fortified position.",
        "objective": "Force surrender through attrition and isolation.",
        "advantages": [
            "Reduces need for direct assault",
            "Can wear down defenders"
        ],
        "disadvantages": [
            "Time-consuming",
            "Resource intensive"
        ],
        "counter_tactics": [
            "Breakout operations",
            "Relief armies",
            "Stockpiling supplies"
        ],
        "terrain": ["Fortresses", "Cities"],
        "historical_examples": ["Siege of Alesia (52 BC)"],
        "notable_commanders": ["Julius Caesar"],
        "effectiveness": "Moderate to High"
    },

    {
        "name": "Scorched Earth",
        "category": "Defensive",
        "era": "Ancient–Modern",
        "description": "Destroy resources that could benefit an invading force.",
        "objective": "Deny supplies and slow enemy advances.",
        "advantages": [
            "Weakens logistics",
            "Forces enemy dependence on supply lines"
        ],
        "disadvantages": [
            "Damages own territory",
            "Civilian hardship"
        ],
        "counter_tactics": [
            "Improved logistics",
            "Alternative supply routes"
        ],
        "terrain": ["Any"],
        "historical_examples": ["Russian Campaign against Napoleon (1812)"],
        "notable_commanders": ["Mikhail Kutuzov"],
        "effectiveness": "High"
    },

    {
        "name": "Blitzkrieg",
        "category": "Combined Arms",
        "era": "20th Century",
        "description": "Rapid, coordinated attacks using armor, infantry, and air support.",
        "objective": "Break through defenses and collapse enemy organization.",
        "advantages": [
            "Speed",
            "Shock effect",
            "Operational flexibility"
        ],
        "disadvantages": [
            "Logistics dependent",
            "Vulnerable if momentum stalls"
        ],
        "counter_tactics": [
            "Defense in depth",
            "Strategic withdrawal",
            "Anti-armor operations"
        ],
        "terrain": ["Open terrain"],
        "historical_examples": ["Invasion of France (1940)"],
        "notable_commanders": ["Heinz Guderian"],
        "effectiveness": "Very High"
    },

    {
        "name": "Defense in Depth",
        "category": "Defensive",
        "era": "Ancient–Modern",
        "description": "Use multiple defensive layers rather than a single front line.",
        "objective": "Absorb attacks and exhaust the enemy.",
        "advantages": [
            "Resilient",
            "Limits breakthrough opportunities"
        ],
        "disadvantages": [
            "Requires space",
            "Requires planning"
        ],
        "counter_tactics": [
            "Concentrated assault",
            "Encirclement"
        ],
        "terrain": ["Various"],
        "historical_examples": ["Battle of Kursk (1943)"],
        "notable_commanders": ["Georgy Zhukov"],
        "effectiveness": "High"
    },

    {
        "name": "Hit-and-Run",
        "category": "Guerrilla Warfare",
        "era": "Ancient–Modern",
        "description": "Conduct quick attacks and withdraw before a decisive engagement.",
        "objective": "Wear down a stronger opponent over time.",
        "advantages": [
            "Low resource requirement",
            "Flexible"
        ],
        "disadvantages": [
            "Limited territorial gains",
            "Requires mobility"
        ],
        "counter_tactics": [
            "Rapid response forces",
            "Intelligence gathering"
        ],
        "terrain": ["Mountains", "Forests", "Urban areas"],
        "historical_examples": ["Various guerrilla campaigns"],
        "notable_commanders": ["Vo Nguyen Giap"],
        "effectiveness": "Moderate to High"
    },

    {
        "name": "Encirclement",
        "category": "Offensive",
        "era": "Ancient–Modern",
        "description": "Surround an enemy force and cut off escape routes.",
        "objective": "Force surrender or destruction of enemy forces.",
        "advantages": [
            "Can decisively defeat larger forces",
            "Reduces enemy maneuverability"
        ],
        "disadvantages": [
            "Requires significant coordination",
            "Can overextend attackers"
        ],
        "counter_tactics": [
            "Breakout operations",
            "Relief attacks"
        ],
        "terrain": ["Open terrain"],
        "historical_examples": ["Battle of Stalingrad (1942–43)"],
        "notable_commanders": ["Georgy Zhukov"],
        "effectiveness": "Very High"  
}]