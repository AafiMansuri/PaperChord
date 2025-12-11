"""
Genre-specific chord progression patterns based on music theory.
"""
from typing import List
from schemas import GenreSpec, Pattern, KeyType

POP_MINOR_PATTERNS = [
    Pattern(
        id="cinematic_pop_minor_1",
        roman=["VII", "iv", "i", "v"],
        description="Dark and moody sequence that begins with the bold VII, then sinks into a somber minor descent",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_2",
        roman=["VI", "III", "iv", "i"],
        description="Bittersweet rising energy followed by a gentle collapse into the tonic",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_3",
        roman=["VII", "iv", "VI", "i"],
        description="Epic and dramatic; Mixolydian-flavored VII adds scale-wide openness",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_4",
        roman=["iv", "VI", "v", "i"],
        description="Classic modern pop melancholy; descending tension resolves quietly",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_5",
        roman=["VI", "v", "III", "i"],
        description="Dark and driving; major III surprises before dropping into the tonic",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_6",
        roman=["VII", "v", "i", "VI"],
        description="Dreamy and wistful; ends on VI for a lingering unresolved cinematic mood",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_7",
        roman=["i", "v", "III", "VII"],
        description="Catchy and modern; climbs from tension into a bright, anthemic upper-register lift",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_8",
        roman=["v", "i", "VII", "iv"],
        description="Soft dominant to tonic, then shifting into an anthemic minor verse feel",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_9",
        roman=["III", "iv", "i", "v"],
        description="Cinematic and yearning; major III brightens the darkness before sinking back",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="cinematic_pop_minor_10",
        roman=["iv", "i", "VI", "v"],
        description="Moody and atmospheric; starts away from tonic for instant emotional pull",
        key_type=KeyType.MINOR
    ),
        
    Pattern(
        id="pop_minor_emotional_1",
        roman=["i", "VI", "III", "VII"],
        description="Emotional pop ballad - ascending hopeful movement",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_dance_1",
        roman=["i", "i", "iv", "VI"],
        description="Dance pop with persistent tonic - creates hypnotic groove",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_tension_1",
        roman=["i", "v", "iv", "VI"],
        description="Melancholic pop with natural minor v - softer, introspective",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_radio_1",
        roman=["VI", "VII", "i", "i"],
        description="Radio-friendly minor - starts on VI for brighter entry",
        key_type=KeyType.MINOR
    ),
    
    Pattern(
        id="pop_minor_dramatic_1",
        roman=["i", "VII", "VI", "v"],
        description="Dramatic pop with descending motion",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_alternative_1",
        roman=["VII", "v", "i", "iv"],
        description="Alternative pop starting on VII",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_uplifting_1",
        roman=["iv", "VI", "III", "VII"],
        description="Uplifting minor with major chord focus",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_classic_1",
        roman=["i", "VII", "iv", "VI"],
        description="Classic minor pop progression",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_building_1",
        roman=["i", "VI", "iv", "VII"],
        description="Building energy pop progression",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="pop_minor_anthemic_1",
        roman=["VII", "III", "VI", "i"],
        description="Anthemic pop with major-heavy progression",
        key_type=KeyType.MINOR
    ),
]

POP_MAJOR_PATTERNS = [

    Pattern(
        id="major_pop_1",
        roman=["IV", "V", "iii", "vi"],
        description="Dreamy and wistful; soft indie-pop hue reminiscent of Lorde’s brighter moments",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_2",
        roman=["V", "vi", "IV", "I"],
        description="Chill, romantic, slightly retro vibe—like a mellow Harry Styles B-side",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_3",
        roman=["iii", "vi", "IV", "V"],
        description="Fresh and shimmering—feels like a synth-pop chorus with hopeful melancholy",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_4",
        roman=["ii", "IV", "I", "V"],
        description="Soft, elegant, and cinematic; perfect for emotional ballads",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_5",
        roman=["I", "V", "ii", "IV"],
        description="Wholesome and bright—like uplifting acoustic-driven singer-songwriter pop",
        key_type=KeyType.MAJOR
    ),    
    Pattern(
        id="major_pop_6",
        roman=["V", "I", "vi", "iii"],
        description="Laid-back groove; feels like chilled electronic pop",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_7",
        roman=["iii", "I", "IV", "vi"],
        description="A touch of mystery inside a bright major palette—modern alt-pop flavor",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_8",
        roman=["IV", "vi", "I", "V"],
        description="Open, anthemic, radio-ready pop progression",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_9",
        roman=["ii", "vi", "IV", "I"],
        description="Soft, emotional verse energy—like a slow pop build into something bigger",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="major_pop_10",
        roman=["V", "iii", "vi", "IV"],
        description="Shimmering modern pop with subtle emotional lift—feels like a dreamy, atmospheric chorus",
        key_type=KeyType.MAJOR
    ),

    # Existing 4
    Pattern(
        id="pop_major_classic_1",
        roman=["I", "V", "vi", "IV"],
        description="The 'four chord song' - timeless pop progression",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_doo_wop_1",
        roman=["I", "vi", "IV", "V"],
        description="50s doo-wop progression - nostalgic and sweet",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_alternative_1",
        roman=["vi", "IV", "I", "V"],
        description="Start on vi for bittersweet modern pop feel",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_upbeat_1",
        roman=["I", "iii", "IV", "V"],
        description="Bright uplifting pop with rare iii chord",
        key_type=KeyType.MAJOR
    ),

    Pattern(
        id="pop_major_jazz_1",
        roman=["I", "vi", "ii", "V"],
        description="Jazz-influenced pop progression",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_emotional_1",
        roman=["I", "iii", "IV", "vi"],
        description="Emotional pop with iii color",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_smooth_1",
        roman=["I", "IV", "ii", "V"],
        description="Smooth pop with ii-V movement",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_lifted_1",
        roman=["IV", "I", "vi", "V"],
        description="Pop starting on IV for lift",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_modern_1",
        roman=["vi", "I", "V", "IV"],
        description="Modern pop progression",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="pop_major_simple_1",
        roman=["I", "vi", "I", "V"],
        description="Simple effective pop pattern",
        key_type=KeyType.MAJOR
    ),
]

TRAP_MINOR_PATTERNS = [
    Pattern(
        id="trap_minor_drill_dark_1",
        roman=["i", "iidim", "v", "VI"],
        description="Dark UK drill flavor with tense minor movement",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_anthemic_1",
        roman=["VI", "VII", "i", "v"],
        description="Anthemic, big-energy trap reminiscent of modern stadium hip-hop",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_noir_1",
        roman=["i", "III", "VII", "iv"],
        description="Noir-style progression with unsettling brightness from III",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_bounce_1",
        roman=["VII", "i", "v", "iv"],
        description="Hard bounce trap rhythm with descending tension",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_haunted_1",
        roman=["i", "iidim", "III", "i"],
        description="Haunted trap with eerie movements and return to tonic",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_foggy_1",
        roman=["i", "v", "iv", "iv"],
        description="Foggy, reverb-heavy progression with persistent dark coloring",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_brooding_1",
        roman=["v", "VI", "VII", "i"],
        description="Brooding and moody with a dramatic buildup into tonic",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_ruthless_1",
        roman=["i", "VII", "v", "v"],
        description="Aggressive & relentless—perfect for hard-hitting verses",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_urban_1",
        roman=["VI", "i", "v", "VII"],
        description="Urban melodic trap with confident rising motion",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_minimal_drift_1",
        roman=["VII", "VI", "i", "i"],
        description="Minimal and hypnotic, perfect for loop-based storytelling",
        key_type=KeyType.MINOR
    ),

    Pattern(
        id="trap_minor_dark_1",
        roman=["i", "iv", "i", "VI"],
        description="Dark trap with subdominant tension",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_menacing_1",
        roman=["i", "i", "v", "VI"],
        description="Menacing trap with extended tonic",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_aggressive_1",
        roman=["i", "VII", "iv", "iv"],
        description="Aggressive trap with doubled iv ending",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_minimal_1",
        roman=["i", "VI", "i", "VI"],
        description="Minimal two-chord trap oscillation",
        key_type=KeyType.MINOR
    ),
    

    Pattern(
        id="trap_minor_drifting_1",
        roman=["i", "VII", "iv", "VI"],
        description="Melancholic floating trap",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_moody_1",
        roman=["VI", "iv", "i", "v"],
        description="Moody and emotional trap",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_dissonant_1",
        roman=["i", "iidim", "VII", "i"],
        description="Dissonant eerie trap/drill",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_smooth_1",
        roman=["VI", "v", "i", "VII"],  
        description="Smooth drill progression",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_resolution_1",
        roman=["i", "VI", "VII", "i"],
        description="Classic trap with resolution",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="trap_minor_jazz_1",
        roman=["i", "iidim", "v", "i"],
        description="Jazz-influenced trap",
        key_type=KeyType.MINOR
    ),
]

TRAP_MAJOR_PATTERNS = [
    Pattern(
        id="trap_major_1",
        roman=["V", "I", "vi", "IV"],
        description="Bouncy, confident trap with punchy major resolution",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_2",
        roman=["IV", "V", "I", "vi"],
        description="Upward-lifting trap progression with classic pop energy",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_3",
        roman=["IV", "I", "iii", "vi"],
        description="Soft major trap with introspective color on iii",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_diminished_1",
        roman=["I", "ii", "viidim", "V"],
        description="Dark trap twist; viidim injects subtle drama before dominant",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_5",
        roman=["I", "iii", "vi", "IV"],
        description="Versatile major trap loop with smooth cinematic flavor",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_minimal_4",
        roman=["vi", "vi", "I", "I"],
        description="Smooth minimal trap; subtle motion between minor-color vi and tonic",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_17",
        roman=["iii", "IV", "I", "V"],
        description="Dreamy trap loop with modern melodic sensibility",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_16",
        roman=["IV", "vi", "V", "I"],
        description="Trap with smooth rising motion, perfect for atmospheric verses",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_13",
        roman=["ii", "V", "IV", "I"],
        description="Classic jazzy-infused trap loop with major swing",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_14",
        roman=["vi", "IV", "iii", "V"],
        description="Modern melodic trap with subtle tension and release",
        key_type=KeyType.MAJOR
    ),

    Pattern(
        id="trap_major_dark_1",
        roman=["vi", "vi", "ii", "V"],
        description="Dark trap in major - starts on vi",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_moody_1",
        roman=["vi", "IV", "vi", "V"],
        description="Moody trap emphasizing relative minor",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_atmospheric_1",
        roman=["ii", "vi", "IV", "IV"],
        description="Atmospheric trap with ii-vi movement",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_bouncy_1",
        roman=["I", "vi", "I", "vi"],
        description="Bouncy trap alternating major-minor",
        key_type=KeyType.MAJOR
    ),

    Pattern(
        id="trap_major_extended_1",
        roman=["I", "I", "V", "vi"],
        description="Extended tonic trap",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_lifted_1",
        roman=["IV", "I", "V", "vi"],
        description="Lifted trap starting on IV",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_crossover_1",
        roman=["I", "IV", "vi", "V"],
        description="Pop-trap crossover progression",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_resolution_1",
        roman=["vi", "IV", "I", "I"],
        description="Minor start with major resolution",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_building_1",
        roman=["vi", "IV", "V", "I"],
        description="Building resolution trap",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="trap_major_bounce_1",
        roman=["vi", "V", "vi", "V"],
        description="Two-chord bounce trap",
        key_type=KeyType.MAJOR
    ),
]
RNB_MINOR_PATTERNS = [
    Pattern(
        id="rnb_minor_deep_soul_1",
        roman=["iv", "i", "VI", "III"],
        description="Deep soulful R&B with warm III lift",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_midnight_1",
        roman=["III", "VI", "iv", "i"],
        description="Late-night alternative R&B; descending emotional arc",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_wavy_1",
        roman=["VII", "v", "i", "III"],
        description="Wavy, atmospheric R&B with a soft dominant pull",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_etheral_1",
        roman=["VI", "III", "VII", "iv"],
        description="Ethereal R&B starting on VI for soft brightness",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_luxury_1",
        roman=["III", "VII", "VI", "i"],
        description="Luxurious, lush R&B with descending elegance",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_floating_1",
        roman=["iv", "i", "VII", "VI"],
        description="Floating neo-soul style with bittersweet descent",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_melancholy_1",
        roman=["v", "iv", "i", "III"],
        description="Melancholy R&B with v-iv tension and III release",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_drip_1",
        roman=["VII", "VI", "iv", "i"],
        description="Modern trap-soul/R&B hybrid with moody downward glide",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_tension_1",
        roman=["v", "VII", "III", "i"],
        description="High-tension R&B using v to VII lift into emotional III",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_dreamy_1",
        roman=["VI", "iv", "III", "i"],
        description="Dreamy, soft-focus R&B with gentle closure",
        key_type=KeyType.MINOR
    ),

    Pattern(
        id="rnb_minor_smooth_1",
        roman=["i", "iv", "VII", "III"],
        description="Smooth R&B with major III resolution",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_sultry_1",
        roman=["i", "v", "i", "iv"],
        description="Sultry R&B with natural minor v",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_modern_1",
        roman=["i", "VI", "iv", "VII"],
        description="Modern R&B progression with smooth movement",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_neo_soul_1",
        roman=["i", "VII", "v", "VI"],
        description="Neo-soul influenced with v-VI resolution",
        key_type=KeyType.MINOR
    ),
    
    Pattern(
        id="rnb_minor_bright_1",
        roman=["i", "III", "VI", "VII"],
        description="Neo-soul bright with major chord emphasis",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_ascending_1",
        roman=["i", "VII", "III", "VI"],
        description="Ascending R&B progression",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_groove_1",
        roman=["v", "i", "III", "VII"],
        description="Groovy R&B starting on v",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_soulful_1",
        roman=["i", "VII", "VI", "v"],
        description="Soulful descent progression",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_lifted_1",
        roman=["VI", "v", "i", "VII"],
        description="R&B starting on VI",
        key_type=KeyType.MINOR
    ),
    Pattern(
        id="rnb_minor_resolution_1",
        roman=["VI", "VII", "i", "i"],
        description="Gospel-influenced resolution to tonic",
        key_type=KeyType.MINOR
    ),
]

RNB_MAJOR_PATTERNS = [
    Pattern(
        id="rnb_major_warm_1",
        roman=["I", "vi", "IV", "ii"],
        description="Warm, smooth R&B w gith ii pre-dominant color",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_alt_1",
        roman=["iii", "I", "IV", "ii"],
        description="Alternative R&B with shifting brightness from iii",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_flow_1",
        roman=["IV", "ii", "I", "V"],
        description="Flowy R&B with soft IV to ii descent",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_dreamy_1",
        roman=["I", "IV", "ii", "vi"],
        description="Dreamy, airy R&B starting bright and ending warm",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_sensual_1",
        roman=["IV", "iii", "vi", "ii"],
        description="Sensual neo-soul movement with iii glide",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_romantic_1",
        roman=["ii", "V", "iii", "vi"],
        description="Romantic R&B progression with ii to V movement and iii glow",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_alt_soul_1",
        roman=["vi", "ii", "IV", "I"],
        description="Alternative soulful R&B starting on vi",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_pure_1",
        roman=["I", "V", "IV", "ii"],
        description="Pure, uplifting R&B with gentle downward movement",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_nostalgic_1",
        roman=["V", "iii", "I", "IV"],
        description="Nostalgic early-2000s R&B flavor",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_melty_1",
        roman=["vi", "I", "iii", "IV"],
        description="Melty, modern R&B with rising iii to IV lift",
        key_type=KeyType.MAJOR
    ),


    Pattern(
        id="rnb_major_soul_1",
        roman=["I", "iii", "vi", "V"],
        description="Classic soul with iii chord color",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_smooth_1",
        roman=["vi", "iii", "IV", "I"],
        description="Smooth R&B with iii passing chord",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_gospel_1",
        roman=["I", "vi", "ii", "V"],
        description="Gospel-influenced R&B turnaround",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_groove_1",
        roman=["vi", "V", "IV", "V"],
        description="Groovy R&B with V-IV-V movement",
        key_type=KeyType.MAJOR
    ),
    
    Pattern(
        id="rnb_major_color_1",
        roman=["vi", "iii", "V", "iii"],
        description="R&B with repeated iii color tone",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_descending_1",
        roman=["I", "V", "vi", "iii"],
        description="Descending R&B progression",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_resolution_1",
        roman=["vi", "I", "V", "I"],
        description="R&B with strong tonic resolution",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_jazz_1",
        roman=["ii", "V", "I", "vi"],
        description="Jazz-influenced ii-V-I R&B",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_deceptive_1",
        roman=["I", "IV", "V", "vi"],
        description="R&B with deceptive resolution to vi",
        key_type=KeyType.MAJOR
    ),
    Pattern(
        id="rnb_major_tension_1",
        roman=["vi", "V", "IV", "I"],
        description="R&B with tension-release movement",
        key_type=KeyType.MAJOR
    ),
]   

def get_genre_specs() -> List[GenreSpec]:
    """Return all genre specifications with split major/minor patterns."""
    return [
        GenreSpec(
            name="trap",
            major_patterns=TRAP_MAJOR_PATTERNS,
            minor_patterns=TRAP_MINOR_PATTERNS,
            bpm_range=(120, 160),
            moods=[
                "dark", "aggressive", "atmospheric", "menacing", "minimal",
                "drill", "noir", "bounce", "haunted", "foggy", "brooding",
                "ruthless", "urban", "hypnotic", "dissonant", "floating",
                "hard", "relentless", "confident", "melodic"
            ]
        ),
        GenreSpec(
            name="pop",
            major_patterns=POP_MAJOR_PATTERNS,
            minor_patterns=POP_MINOR_PATTERNS,
            bpm_range=(100, 140),
            moods=[
                "uplifting", "emotional", "catchy", "radio-friendly", "dance",
                "cinematic", "epic", "dreamy", "wistful", "bittersweet",
                "driving", "anthemic", "yearning", "moody", "indie",
                "chill", "romantic", "retro", "shimmering", "fresh",
                "elegant", "wholesome", "acoustic", "laid-back", "mystery"
            ]
        ),
        GenreSpec(
            name="rnb",  
            major_patterns=RNB_MAJOR_PATTERNS,
            minor_patterns=RNB_MINOR_PATTERNS,
            bpm_range=(70, 100),
            moods=[
                "smooth", "soulful", "sultry", "groove", "neo-soul",
                "deep", "warm", "midnight", "wavy", "ethereal",
                "luxurious", "floating", "melancholy", "drip", "tension",
                "dreamy", "bright", "ascending", "lifted", "sensual",
                "flowy", "nostalgic", "melty", "gospel", "romantic"
            ]
        )
    ]