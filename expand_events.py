#!/usr/bin/env python3
"""
Expand upcoming event descriptions to 200+ words using template-based expansion.
Adds venue context, genre tips, and practical details from frontmatter.
"""
import glob
import json
import os
import re
from datetime import date

EVENTS_DIR = os.path.join(os.path.dirname(__file__), 'src/pages/chattanooga/events')
VENUES_FILE = os.path.join(os.path.dirname(__file__), 'src/data/venues.json')
TARGET_WORDS = 200

VENUE_CONTEXT = {
    'the-signal': (
        'The Signal is a standing-room concert hall at 21 Choo Choo Ave in downtown Chattanooga, next to the Chattanooga Choo Choo hotel. '
        'The room holds around 1,200 people on the main floor. '
        'General admission means first come, first served for position near the stage. '
        'Arrive at least 30 minutes before showtime for a good spot. '
        'Street parking is available on Choo Choo Ave and in the surface lots nearby. '
        'The bar runs the full length of the room, with a second bar near the back. '
        'The venue is accessible from the lobby of the Choo Choo hotel. '
        'Most Signal shows are 18+ or 21+. Check the ticket page for the age policy.'
    ),
    'songbirds': (
        'Songbirds is an intimate listening room at 35 Station St in downtown Chattanooga, inside the Chattanooga Choo Choo complex. '
        'The room holds around 200 people, keeping every spot close to the stage. '
        'Most shows are reserved seating or general admission standing. '
        'Arrive 30 minutes early to find your seat and get a drink from the bar before the show starts. '
        'Parking is available in the Choo Choo surface lot off Market St or on Station St. '
        'Most shows at Songbirds are 21+. Check the event page for the age policy before you go.'
    ),
    'barrelhouse-ballroom': (
        'Barrelhouse Ballroom is a standing-room venue at 1501 Long St in the Southside neighborhood of Chattanooga. '
        'The room has a wide open dance floor, a bar along the wall, and a raised stage. '
        'The venue is cashless — no cash at the bar or at the door. '
        'Street parking is available on Long St and the surrounding Southside blocks. '
        'The Southside has several bars and restaurants within walking distance. '
        'Most shows are 18+ or 21+. The dance floor fills quickly on weekend nights, so plan to arrive close to door time.'
    ),
    'memorial-auditorium': (
        'Memorial Auditorium is a historic 1924 venue at 399 McCallie Ave with over 1,800 seats. '
        'The seating spans the main floor and a wrap-around balcony. '
        'The building is managed by the Tivoli Theatre Foundation and hosts a wide range of performances. '
        'Parking is available in the adjacent lot on McCallie Ave and on surrounding streets. '
        'The venue is about five minutes east of downtown Chattanooga. '
        'Arrive early to find parking and get settled before the show begins.'
    ),
    'tivoli-theatre': (
        'The Tivoli Theatre is a restored 1921 performing arts venue at 709 Broad St in downtown Chattanooga. '
        'The ornate interior seats around 1,700 people across the main floor and a curved balcony. '
        'The building is listed on the National Register of Historic Places. '
        'Downtown parking garages are available on Broad St and Market St. '
        'The Tivoli is managed by the Tivoli Theatre Foundation and hosts Broadway touring productions, concerts, and community events. '
        'Late arrivals may be held in the lobby until a suitable break between acts.'
    ),
    'walker-theatre': (
        'Walker Theatre is a restored 1921 venue at 707 Broad St in downtown Chattanooga, one door down from the Tivoli. '
        'The intimate space seats fewer than 400 and hosts concerts, comedy, and the Bobby Stone Film Series. '
        'The historic building has excellent sightlines from every seat. '
        'Parking is on Broad St and in the nearby downtown garages on Market St and 7th St. '
        'Walker Theatre is walkable from most downtown Chattanooga hotels and restaurants.'
    ),
    'comedy-catch': (
        'The Comedy Catch is at 29 Station St inside the Chattanooga Choo Choo complex. '
        'The club is a seated room with tables arranged in rows facing the stage. '
        'A two-drink minimum applies at most shows. '
        'Arrive 30 minutes before showtime to get a good table and settle in before the lights go down. '
        'The Choo Choo parking lot is accessible off Market St. '
        'Most shows are rated R and are 18+ or 21+. Check the age policy on the ticket page before you go.'
    ),
    'wanderlinger': (
        'WanderLinger Brewing Company is at 55 Station St in downtown Chattanooga. '
        'The taproom pours its own craft beers alongside rotating guest taps. '
        'Station St is walkable to other downtown venues, restaurants, and parking garages. '
        'Street parking is available along Station St and the blocks nearby. '
        'The taproom has indoor seating and a patio. '
        'Most events at WanderLinger are 21+.'
    ),
    'creative-discovery-museum': (
        'The Creative Discovery Museum is at 321 Chestnut St in downtown Chattanooga, one block from the Tennessee Aquarium. '
        'The museum focuses on interactive, hands-on exhibits for children up to age 12. '
        'Most programs are included with general museum admission. '
        'Parking is in the garage off Chestnut St or street spots on surrounding blocks. '
        'The museum is a short walk from the Chattanooga waterfront and the Tennessee Aquarium. '
        'Arrive on weekdays or early on weekends to avoid the busiest crowd times.'
    ),
    'woodshop': (
        'The Woodshop Listening Room is at 5500 Saint Elmo Ave in the St. Elmo neighborhood. '
        'St. Elmo sits at the base of Lookout Mountain, about 10 minutes south of downtown Chattanooga. '
        'The venue is intimate with a small number of seats, so reservations are strongly recommended. '
        'The room is known for excellent sound and an attentive listening crowd. '
        'Street parking is available on Saint Elmo Ave and surrounding blocks. '
        'Most Woodshop shows are all ages unless otherwise noted.'
    ),
    'hifi-clydes': (
        'Hi-Fi Clyde\'s is at 122 W Main Street in the Southside neighborhood of Chattanooga. '
        'The room is small with a close, low stage — few bad spots in the house. '
        'Most shows are 21+. Bring a valid ID. '
        'Street parking runs along W Main St and the surrounding Southside blocks. '
        'The Southside is walkable, with bars and restaurants within a short distance. '
        'Hi-Fi Clyde\'s is a no-frills room with a focus on live music. The vibe is casual and local.'
    ),
    'plant-bar': (
        'Plant Bar is at 202 Manufacturers Rd Suite B on the North Shore. '
        'The bar is 100% zero-proof — it serves tea, coffee, and botanical mocktails, no alcohol. '
        'The North Shore is accessible by foot across the pedestrian bridge from downtown. '
        'Street parking is available on Manufacturers Rd. '
        'The bar welcomes guests of all ages and all drinking preferences. '
        'The space has a calm, community-focused vibe, with regular workshops and social events.'
    ),
    'chattery': (
        'The Chattery is a community workshop space at 1800 Rossville Ave Suite 108 in the South Broad district. '
        'The space hosts hands-on workshops, classes, and community events across a wide range of topics. '
        'Free parking is available in front of the building. '
        'Most Chattery classes are small and fill up quickly — register in advance to hold your spot. '
        'The South Broad area is about five minutes south of downtown Chattanooga by car.'
    ),
    'reflection-riding': (
        'Reflection Riding Arboretum and Nature Center is at 400 Garden Road in Chattanooga, near the base of Lookout Mountain. '
        'The property covers over 300 acres of woodland, wetland, and meadow with marked trails. '
        'Free parking is available in the main lot off Garden Road. '
        'Members receive free or discounted access to most programs. '
        'Bring comfortable walking shoes and weather-appropriate layers. '
        'The nature center is about 10 minutes from downtown Chattanooga.'
    ),
    'outdoor-chattanooga': (
        'Outdoor Chattanooga is the City of Chattanooga\'s outdoor recreation center, located at 200 River St in Coolidge Park. '
        'The center runs a rolling calendar of guided hikes, paddling, cycling, climbing, and family programs. '
        'Most programs are free or low-cost and open to the public. '
        'Registration opens two weeks before each event and spots fill quickly for popular programs. '
        'Coolidge Park parking is available in the lot off River St on the North Shore. '
        'The park is walkable from downtown over the pedestrian bridge.'
    ),
    'chattanooga-market': (
        'Chattanooga Market runs every Sunday at First Horizon Park in downtown Chattanooga. '
        'The market features produce, baked goods, prepared foods, crafts, and local artists. '
        'Bring reusable bags and small bills — some vendors prefer cash. '
        'Dogs on leashes are welcome. '
        'Arrive before noon for the best selection from produce stalls. '
        'Parking is available in the garage beneath the stadium or on surrounding streets.'
    ),
    'nightfall': (
        'Nightfall is a free outdoor concert series held at Miller Plaza in downtown Chattanooga. '
        'The plaza has open space for chairs, blankets, and dancing. '
        'Surrounding restaurants and food trucks serve the crowd on concert nights. '
        'No tickets are required. '
        'Arrive early for a good spot on the plaza, especially for popular headliners. '
        'Parking garages on Market St and Broad St serve downtown Chattanooga.'
    ),
    'hunter-museum': (
        'The Hunter Museum of American Art is at 10 Bluff View in the Bluff View Art District, above the Tennessee River. '
        'The building sits on a cliff with panoramic views of the river and North Shore. '
        'Street parking is available on Bluff View and in the surrounding Bluff View neighborhood. '
        'The museum gift shop is open during all events. '
        'Members receive free admission to most programs. '
        'The Bluff View Art District has several restaurants and galleries within walking distance.'
    ),
    'utc-mocs': (
        'McKenzie Arena is at 720 E. Fourth St on the UTC campus, east of downtown Chattanooga. '
        'The arena seats over 11,000 for major events. '
        'Campus parking lots surrounding the arena are available on event days. '
        'Tickets are sold through gomocs.com or at the arena box office. '
        'Arrive 30 minutes before tip-off or start time to clear the gate and find your seat. '
        'Concessions run the perimeter of the main concourse.'
    ),
    'chattanooga-lookouts': (
        'AT&T Field is at 201 Power Alley in downtown Chattanooga, within walking distance of the Tennessee Aquarium and waterfront. '
        'The ballpark serves local food vendors alongside standard ballpark fare. '
        'Most games allow outside food in soft-sided bags — check the gate policy on the Lookouts website. '
        'Parking is available in the lots and garages near the waterfront. '
        'Arrive 30 minutes before first pitch to find parking and pick up food before the game begins.'
    ),
    'acquarium': (
        'The Tennessee Aquarium sits on the Chattanooga waterfront at 1 Broad St in downtown. '
        'The facility spans two buildings: the River Journey building and the Ocean Journey building. '
        'Paid parking is available in the garage on Broad St and in several nearby lots. '
        'Members get free general admission and often discounts on ticketed special events. '
        'The aquarium is walkable from most downtown Chattanooga hotels. '
        'Arrive at opening for the shortest lines on busy weekend days.'
    ),
    'ooltewah-farmers-market': (
        'Ooltewah Farmers Market runs on the east side of Chattanooga in the Ooltewah area. '
        'The market features produce, local goods, and artisan vendors. '
        'Bring reusable bags and cash for vendors who prefer it. '
        'The market is a quick drive from downtown Chattanooga and serves the growing Ooltewah and Cambridge Square communities. '
        'Arrive early for the best produce selection.'
    ),
    'bessie-smith-cultural-center': (
        'The Bessie Smith Cultural Center is at 200 E M.L. King Blvd in downtown Chattanooga. '
        'The center is named for the legendary blues singer who was born in Chattanooga. '
        'The facility hosts exhibitions, performances, and community events celebrating African American culture. '
        'Street parking is available on M.L. King Blvd. '
        'The center is a short walk from many downtown hotels and restaurants.'
    ),
    'chattanooga-symphony': (
        'The Chattanooga Symphony and Opera performs at several Chattanooga venues including the Tivoli Theatre and Memorial Auditorium. '
        'Check the event page for the specific venue and address. '
        'Tickets are available through the CSO website or at the box office. '
        'Members and season ticket holders receive priority seating and discounts. '
        'Formal attire is not required, but many guests dress smart-casual for evening performances. '
        'Arrive 15 minutes early to find your seat before the performance begins.'
    ),
    'princess-theatre': (
        'The Princess Theatre is a restored historic venue in Decatur, Alabama, about 90 minutes south of Chattanooga. '
        'The elegant 1887 building seats around 900 and hosts touring acts, Broadway shows, and community performances. '
        'Parking is available on the surrounding streets in downtown Decatur. '
        'Tickets are sold through the Princess Theatre box office and website. '
        'Plan for the drive time and book tickets well in advance for popular shows.'
    ),
    'improv-chattanooga': (
        'Improv Chattanooga offers comedy classes and performances in the Chattanooga area. '
        'Shows and classes are typically held at The Chattery at 1800 Rossville Ave. '
        'Free parking is in front of the building. '
        'Improv shows are fast-paced and audience-interactive — no two shows are the same. '
        'Most Improv Chattanooga shows are family-friendly unless noted otherwise.'
    ),
    'crabtree-farms': (
        'Crabtree Farms is a working urban farm at 1000 E 30th St in Chattanooga. '
        'The farm grows vegetables, herbs, and flowers and offers community programs and workshops year-round. '
        'Free parking is in the farm lot. '
        'Wear comfortable shoes that can get muddy and bring layers for cooler mornings. '
        'Events often sell out — register in advance through the Crabtree Farms website.'
    ),
    'sequatchie-cove-farm': (
        'Sequatchie Cove Farm is a pasture-based farm in Sequatchie Valley, about an hour from Chattanooga. '
        'The farm hosts seasonal workshops, dinners, and skill-based programs rooted in sustainable agriculture. '
        'Parking is on-site. '
        'Wear outdoor-appropriate clothes and shoes for farm settings. '
        'Events fill up quickly — register as early as possible to secure your spot.'
    ),
    'lookout-wild-film-festival': (
        'Lookout Wild Film Festival is Chattanooga\'s outdoor and adventure film festival held each January at UTC Fine Arts Center. '
        'The festival screens documentary and short films covering climbing, trail running, rafting, conservation, and wilderness stories. '
        'Tickets are sold by session and by day pass. '
        'UTC Fine Arts Center is at 615 McCallie Ave on the UTC campus. '
        'Campus parking is available in the adjacent lots. '
        'The festival draws outdoor enthusiasts, athletes, and filmmakers from across the region.'
    ),
    'chattanooga-track-club': (
        'Chattanooga Track Club races take place on road and trail courses throughout the Chattanooga area. '
        'Most races start in the morning and are open to runners and walkers of all experience levels. '
        'Register in advance through the event page — race day registration is not always available. '
        'Arrive at least 30 minutes before the start to pick up your bib and warm up. '
        'Bring water and check the course map on the club website before race day.'
    ),
    'chattanooga-boat-show': (
        'The Chattanooga Boat Show takes place at the Chattanooga Convention Center at One Carter Plaza. '
        'The show features new and used boats, marine accessories, and watersports vendors. '
        'Parking is available in the Convention Center garage and in nearby downtown lots. '
        'Tickets are sold at the door or in advance through the event website. '
        'The convention center is located in the heart of downtown Chattanooga, walkable from many hotels.'
    ),
    'chattanooga-cars-and-coffee': (
        'Chattanooga Cars and Coffee is a monthly gathering for car enthusiasts at a rotating location in the Chattanooga area. '
        'Attendees show and display vehicles of all makes and eras while chatting over coffee. '
        'The event is typically free to attend and spectators are welcome. '
        'Arrive early for the largest variety of cars. '
        'Check the event page for the current location and start time.'
    ),
    'touch-the-sky-events': (
        'Touch the Sky Events hosts markets and specialty festivals at various Chattanooga-area venues. '
        'Events are typically indoors and feature local vendors, makers, and food. '
        'Admission varies by event — check the event page for ticket prices. '
        'Bring reusable bags and cash as a backup for vendors who prefer it.'
    ),
    'shop-the-market-at': (
        'Shop the Market at the Choo Choo takes place on the grounds of the historic Chattanooga Choo Choo hotel at 1400 Market St. '
        'The market features local vendors, artisans, food, and specialty products. '
        'Parking is available in the Choo Choo surface lot and on surrounding streets. '
        'Dogs on leashes are typically welcome at outdoor events. '
        'Bring reusable bags and small bills for vendors who prefer cash.'
    ),
    'pucketts-restaurant': (
        'Puckett\'s Restaurant is a Tennessee-based chain known for live music alongside Southern comfort food. '
        'The Chattanooga location hosts regular live performances in an informal, restaurant setting. '
        'Reservations are recommended for shows. '
        'The restaurant serves a full menu during performances. '
        'Check the Puckett\'s website for the specific address and parking information.'
    ),
    'reading-room-bar': (
        'The Reading Room Bar is a bookstore and bar in Chattanooga that hosts author readings, book clubs, and literary events. '
        'The space combines a curated book selection with cocktails and a relaxed, literary atmosphere. '
        'Events are often free or low-cost and open to book lovers of all reading levels. '
        'Check the Reading Room social pages for current event details and any reservation requirements.'
    ),
    'barking-legs': (
        'Barking Legs Theater is a small experimental performance space at 1307 Dodds Ave in East Chattanooga. '
        'The intimate venue hosts avant-garde theater, dance, music, and performance art. '
        'Seating is limited — arrive early or reserve in advance. '
        'Street parking is available on Dodds Ave. '
        'Barking Legs is a beloved community arts space known for taking creative risks.'
    ),
    'walker-rocks': (
        'Walker Rocks events take place at various trail and outdoor locations in the Chattanooga area. '
        'Most events are trail runs, hikes, or outdoor challenges in the region\'s mountain parks. '
        'Register in advance through the event page. '
        'Arrive early to pick up your race packet and warm up before the start. '
        'Wear trail-appropriate shoes and check the event page for required gear.'
    ),
    'southern-adventist-university': (
        'Southern Adventist University is a private liberal arts university in Collegedale, TN, about 20 minutes east of Chattanooga. '
        'The campus hosts concerts, choral performances, and special events open to the public. '
        'Free parking is available on campus. '
        'Most university events are open to all ages and free or low-cost to attend. '
        'Check the SAU events page for specific venue and start time.'
    ),
    'mash-and-hops': (
        'Mash and Hops is a craft beer-focused venue in the Chattanooga area hosting regular events and beer releases. '
        'Events are typically 21+ and include beer tastings, shares, and social gatherings for craft beer enthusiasts. '
        'Check the venue website for the current address and event details.'
    ),
    'national-cornbread-festival': (
        'The National Cornbread Festival takes place in South Pittsburg, TN, about 40 minutes west of Chattanooga. '
        'The festival celebrates Lodge Cast Iron and local Southern food traditions. '
        'Parking is on the streets and lots surrounding the South Pittsburg downtown. '
        'Bring cash and an appetite — dozens of vendors serve cornbread in every form. '
        'The festival draws visitors from across the region each spring.'
    ),
    'nothin-like-ringgold': (
        'Nothin\' Like Ringgold events take place in historic downtown Ringgold, GA, about 20 minutes south of Chattanooga. '
        'Ringgold is a small town with a Civil War history and an active downtown events calendar. '
        'Street parking is available throughout downtown Ringgold. '
        'The drive from Chattanooga is straightforward via I-75 South.'
    ),
    'take-root-studio': (
        'Take Root Studio hosts craft markets and artisan events in the Chattanooga area. '
        'Events feature local makers selling handmade goods across a range of categories. '
        'Bring reusable bags and cash as a backup. '
        'Check the Take Root Studio social pages for the event location and hours.'
    ),
    'chattanooga-theatre-centre': (
        'Chattanooga Theatre Centre is a community theater at 400 River St on the North Shore of Chattanooga. '
        'The theater produces professional-quality shows with a volunteer cast and crew drawn from the local community. '
        'The main stage seats around 275 people. '
        'Parking is available in the lot adjacent to the theater and on the surrounding North Shore streets. '
        'Tickets can be purchased in advance through the CTC website or at the box office before showtime. '
        'The theater is walkable from the pedestrian bridge from downtown Chattanooga.'
    ),
    'convention-center': (
        'The Chattanooga Convention Center is at One Carter Plaza in downtown Chattanooga. '
        'The facility hosts large events, trade shows, and performances in its main hall and breakout spaces. '
        'Parking is available in the adjacent Convention Center garage or in nearby downtown lots. '
        'The convention center is a few blocks from the Tennessee Aquarium and the Chattanooga waterfront. '
        'Arrive early for large events — the garage fills quickly on busy event days.'
    ),
    'the-greenhouse': (
        'The Greenhouse Barrel + Taproom is Oddstory Brewing\'s taproom at 336 E M.L. King Blvd in downtown Chattanooga. '
        'The taproom has indoor and outdoor seating and a rotating selection of Oddstory beers. '
        'Events here range from casual craft nights to ticketed brewery events. '
        'Street parking is available on M.L. King Blvd and surrounding streets. '
        'The taproom is a walkable destination from many downtown Chattanooga hotels and restaurants.'
    ),
    'world-of-wheels-chattanooga': (
        'World of Wheels is a traveling custom car and truck show that visits Chattanooga each winter. '
        'The show features hundreds of custom builds, hot rods, lowriders, and specialty vehicles. '
        'It takes place at the Chattanooga Convention Center at One Carter Plaza in downtown. '
        'Tickets are sold at the door or in advance. '
        'Parking is in the Convention Center garage or in nearby downtown lots. '
        'The show draws car enthusiasts from across the Southeast over its multi-day run.'
    ),
    'chattanooga-comic-con': (
        'Chattanooga Comic Con is a fan convention celebrating comics, pop culture, gaming, and cosplay. '
        'The event draws exhibitors, celebrity guests, and panels across multiple days. '
        'It is typically held at the Chattanooga Convention Center at One Carter Plaza in downtown. '
        'Tickets are sold by day or as weekend passes through the convention website. '
        'Cosplay is encouraged but not required. '
        'Parking is available in the Convention Center garage and surrounding downtown lots.'
    ),
    'chattanooga-christmas-village-holiday-market': (
        'Chattanooga Christmas Village is an annual indoor holiday market held at the Convention Center or other large Chattanooga venues. '
        'The market features hundreds of vendors selling gifts, crafts, food, and seasonal goods. '
        'Admission is charged at the door or through the event website. '
        'Bring reusable bags and cash as backup for vendors who prefer it. '
        'The holiday market fills up on weekends — arriving early or on a weekday gives you more space to browse.'
    ),
    'jasper-main-street': (
        'Jasper Main Street events take place in historic downtown Jasper, TN, about 40 minutes west of Chattanooga. '
        'The small-town downtown hosts seasonal markets, concerts, and community events. '
        'Street parking is available throughout downtown Jasper. '
        'Events are typically free or low-cost and open to all ages.'
    ),
    'museum-center-5ive-points': (
        'The Museum Center at 5ive Points is at 200 Inman Street E in downtown Cleveland, TN, about 30 minutes north of Chattanooga. '
        'The venue hosts cultural exhibits, community events, and special programs. '
        'Parking is available on-site. '
        'Cleveland is accessible via I-75 North from Chattanooga.'
    ),
    'read-house-hotel': (
        'The Read House Hotel is a historic 1872 Curio Collection hotel at 107 W M.L. King Blvd in downtown Chattanooga. '
        'The hotel hosts dining, bars, and events in its historic ballrooms and restaurant spaces. '
        'Valet parking is available at the hotel entrance. '
        'The Read House is walkable from many downtown Chattanooga attractions and parking garages.'
    ),
    'lookout-winery': (
        'Lookout Winery is at 11848 Hwy 41 in Guild, TN, about 25 minutes south of Chattanooga near the base of Lookout Mountain. '
        'The winery sits along the Tennessee River with views of the surrounding bluffs. '
        'Free parking is on-site. '
        'Most Lookout Winery events are 21+. '
        'The drive from Chattanooga is scenic — take Hwy 41 south through the river valley.'
    ),
}

GENRE_TIPS = {
    'music': (
        'Live music shows in Chattanooga span general admission standing rooms and intimate seated listening venues. '
        'Arrive at least 30 minutes before the listed showtime for a good spot and to clear any door line. '
        'Most Chattanooga music venues are cashless. Bring a card. '
        'Check the event page for any age restriction before you go.'
    ),
    'live-music': (
        'Arrive early for the best standing position near the stage. '
        'Most Chattanooga live music venues are 18+ or 21+. '
        'Check the venue website for any support acts going on before the headliner and confirm the age policy.'
    ),
    'live-events': (
        'Check the event page for any age restrictions or ticket requirements before you go. '
        'Arrive a few minutes early to find parking and get settled. '
        'Most Chattanooga venues post clear directions and parking tips on their social pages or website.'
    ),
    'community': (
        'Community events in Chattanooga are typically free or low-cost and welcome all ages. '
        'Bring cash for vendors if the event includes food or crafts. '
        'Parking near Chattanooga parks and plazas fills quickly on weekends, so plan to arrive early or walk from nearby garages.'
    ),
    'farm': (
        'Farm events and outdoor markets are best in the morning when produce is freshest and the temperature is cooler. '
        'Bring reusable bags and small bills for cash-preferred vendors. '
        'Dress for the weather — most of these events run rain or shine. '
        'Comfortable, closed-toe shoes are a good idea for uneven farm ground.'
    ),
    'market': (
        'Bring reusable bags and small bills for cash-preferred vendors. '
        'Arrive early for the best selection from produce and specialty stalls. '
        'Dogs on leashes are welcome at most Chattanooga outdoor markets. '
        'Most markets run rain or shine — check the event page for any weather cancellations.'
    ),
    'sports': (
        'Arrive early to find parking and pick up food before the action starts. '
        'Check the venue website for the bag policy and any prohibited items before you pack. '
        'Most Chattanooga sports venues have on-site concessions and clear signage for entrances and seating sections.'
    ),
    'museum': (
        'Museum programs often sell out before the day of the event — register in advance. '
        'Members typically receive free or discounted access. '
        'Photography is usually permitted in common areas — check with staff if you plan to photograph inside exhibit galleries.'
    ),
    'food-drink': (
        'Food and drink events in Chattanooga often sell out early, especially for weekend sessions. '
        'Register in advance and check the event page for any age restrictions. '
        'Most Chattanooga food events welcome guests at all experience levels — no background required.'
    ),
    'outdoors': (
        'Wear layers for outdoor events in Chattanooga — mornings can be cool even in warmer months. '
        'Bring water, sunscreen, and comfortable closed-toe shoes. '
        'Check the event page for any weather cancellation policy and what gear to bring.'
    ),
    'festivals': (
        'Large festival events in Chattanooga fill parking lots fast. '
        'Plan to use street parking a few blocks out and walk in, or use a downtown parking garage. '
        'Bring cash for vendors and food trucks in addition to card payment. '
        'Arrive early for the best selection and shortest lines.'
    ),
    'live-performance': (
        'Arrive before the listed start time — late seating is often held until an appropriate break in the performance. '
        'Most performing arts venues in Chattanooga are seated and ask that phones be silenced during the show. '
        'Check the venue website for any age restrictions, dress code, or running time before you book.'
    ),
}

def load_venues():
    with open(VENUES_FILE) as f:
        return json.load(f)

def parse_mdx(filepath):
    with open(filepath) as f:
        content = f.read()
    parts = content.split('---', 2)
    if len(parts) < 3:
        return None, None, None
    return parts[0], parts[1], parts[2]

def write_mdx(filepath, pre, frontmatter, body):
    with open(filepath, 'w') as f:
        f.write(f'---{frontmatter}---{body}')

def get_fm_value(fm, key):
    m = re.search(rf'{key}:\s*["\']?(.*?)["\']?\s*\n', fm)
    return m.group(1).strip('"\'') if m else None

def is_upcoming(fm):
    today = date.today().isoformat()
    pub = get_fm_value(fm, 'pubDate')
    if pub and pub >= today:
        return True
    dates_m = re.search(r'eventDates:\s*\[(.*?)\]', fm, re.DOTALL)
    if dates_m:
        all_dates = re.findall(r'\d{4}-\d{2}-\d{2}', dates_m.group(1))
        if any(d >= today for d in all_dates):
            return True
    return False

def word_count(text):
    return len(text.split())

VENUE_NAME_TO_KEY = {
    'the signal': 'the-signal',
    'songbirds': 'songbirds',
    'barrelhouse ballroom': 'barrelhouse-ballroom',
    'memorial auditorium': 'memorial-auditorium',
    'soldiers & sailors memorial auditorium': 'memorial-auditorium',
    'soldiers and sailors memorial auditorium': 'memorial-auditorium',
    'tivoli theatre': 'tivoli-theatre',
    'walker theatre': 'walker-theatre',
    'the comedy catch': 'comedy-catch',
    'comedy catch': 'comedy-catch',
    'wanderlinger': 'wanderlinger',
    'wanderlinger brewing': 'wanderlinger',
    'creative discovery museum': 'creative-discovery-museum',
    'the woodshop': 'woodshop',
    'woodshop listening room': 'woodshop',
    'the woodshop listening room': 'woodshop',
    "hi-fi clyde's": 'hifi-clydes',
    "hi fi clyde's": 'hifi-clydes',
    'plant bar': 'plant-bar',
    'the chattery': 'chattery',
    'reflection riding': 'reflection-riding',
    'outdoor chattanooga': 'outdoor-chattanooga',
    'chattanooga market': 'chattanooga-market',
    'nightfall': 'nightfall',
    'hunter museum': 'hunter-museum',
    'mckenzie arena': 'utc-mocs',
    'at&t field': 'chattanooga-lookouts',
    'tennessee aquarium': 'acquarium',
    'read house hotel': 'read-house-hotel',
    'the read house': 'read-house-hotel',
    'lookout winery': 'lookout-winery',
    'barking legs': 'barking-legs',
    "puckett's restaurant": 'pucketts-restaurant',
    'pucketts': 'pucketts-restaurant',
    'the reading room': 'reading-room-bar',
    'reading room bar': 'reading-room-bar',
    'bessie smith cultural center': 'bessie-smith-cultural-center',
    'crabtree farms': 'crabtree-farms',
    'museum center at 5ive points': 'museum-center-5ive-points',
    'museum center': 'museum-center-5ive-points',
    'sequatchie cove farm': 'sequatchie-cove-farm',
    'chattanooga theatre centre': 'chattanooga-theatre-centre',
    'chattanooga convention center': 'convention-center',
    'convention center': 'convention-center',
    'the greenhouse barrel + taproom': 'the-greenhouse',
    'the greenhouse': 'the-greenhouse',
    'world of wheels': 'world-of-wheels-chattanooga',
    'chattanooga comic con': 'chattanooga-comic-con',
    'chattanooga christmas village holiday market': 'chattanooga-christmas-village-holiday-market',
}

def get_place_tag(fm):
    # Inline format: {type: "place", tag: "slug"} or JSON {"type":"place","tag":"slug"}
    m = re.search(r'type:\s*["\']?place["\']?,?\s*["\']?tag:\s*["\']?([^"\'}\s\n,]+)', fm)
    if m:
        return m.group(1)
    # Block YAML format: type: place\n    tag: slug
    m = re.search(r'type:\s*place\s*\n\s+tag:\s*([^\s\n]+)', fm)
    if m:
        return m.group(1)
    # Fallback: infer from venue name in frontmatter
    venue_name = get_fm_value(fm, 'venue')
    if venue_name:
        key = VENUE_NAME_TO_KEY.get(venue_name.lower().strip())
        if key:
            return key
    return None

def get_genre_tag(fm):
    # Inline format: {type: "genre", tag: "slug"}
    m = re.search(r'type:\s*["\']?genre["\']?,?\s*tag:\s*["\']?([^"\'}\s\n,]+)', fm)
    if m:
        return m.group(1)
    # Block YAML format: type: genre\n    tag: slug
    m = re.search(r'type:\s*genre\s*\n\s+tag:\s*([^\s\n]+)', fm)
    if m:
        return m.group(1)
    return None

_TIME_RE = re.compile(r'^\d{1,2}(:\d{2})?\s*(am|pm)', re.I)
_TIME_SKIP = {'tbd', 'all day', 'see website', 'see event page', 'see ticket link', 'varies'}

def _looks_like_time(time_str):
    """Return True only when time_str is a real clock time, not a placeholder."""
    t = time_str.strip().lower()
    if t in _TIME_SKIP:
        return False
    # Strip parenthetical qualifiers before matching, e.g. "7:30am (marathon start)"
    t = re.sub(r'\(.*?\)', '', t).strip()
    return bool(_TIME_RE.match(t))

def build_practical_closer(fm):
    """Build a substantial practical closing paragraph from frontmatter data."""
    cost = get_fm_value(fm, 'entranceCost') or ''
    time_str = get_fm_value(fm, 'time') or ''
    venue = get_fm_value(fm, 'venue') or ''
    address = get_fm_value(fm, 'address') or ''
    event_link = get_fm_value(fm, 'eventLink') or ''

    sentences = []
    if cost and cost.lower() not in ('see website', 'see ticket link', 'see event page', ''):
        if cost.lower() == 'free':
            sentences.append('This event is free to attend.')
        else:
            sentences.append(f'Admission is {cost}.')
    if time_str and _looks_like_time(time_str):
        sentences.append(f'The event starts at {time_str}.')
    if address:
        sentences.append(f'The venue is at {address}.')
    elif venue:
        sentences.append(f'The event takes place at {venue} in Chattanooga.')
    sentences.append('Plan to arrive a few minutes early to find parking and get settled before the event begins.')
    if venue:
        sentences.append(f'Check the {venue} website or social pages for parking tips, the door policy, and any updates before you go.')
    else:
        sentences.append('Check the event page for the latest details, parking tips, and any updates before you go.')
    if event_link:
        sentences.append('Tickets and event information are available at the link above.')

    return ' '.join(sentences)

def expand_body(fm, body, venues_data):
    existing = body.strip()
    place_tag = get_place_tag(fm)
    genre_tag = get_genre_tag(fm)
    additions = []

    # 1. Venue context (always add if available and not already in body)
    venue_ctx = VENUE_CONTEXT.get(place_tag, '')
    if venue_ctx:
        first_sentence = venue_ctx.split('.')[0].lower()[:40]
        if first_sentence not in existing.lower():
            additions.append(venue_ctx)

    # 2. Genre tips (always add if available)
    genre_tips = GENRE_TIPS.get(genre_tag, '')
    if genre_tips:
        first_sentence = genre_tips.split('.')[0].lower()[:40]
        if first_sentence not in existing.lower():
            additions.append(genre_tips)

    # 3. Venue description from venues.json if still short
    total_wc = word_count(existing) + word_count(' '.join(additions))
    if total_wc < TARGET_WORDS and place_tag:
        venue_desc = venues_data.get(place_tag, {}).get('description', '')
        if venue_desc and len(venue_desc) > 30:
            first = venue_desc.lower()[:40]
            if first not in existing.lower() and not any(first in a.lower() for a in additions):
                additions.append(venue_desc)

    # 4. Practical closer — skip for festival pages (wrong tone/language for annual events)
    if genre_tag != 'festivals':
        closer = build_practical_closer(fm)
        if closer and closer.lower()[:30] not in existing.lower():
            additions.append(closer)

    if not additions:
        return existing

    new_body = existing + '\n\n' + '\n\n'.join(a.strip() for a in additions if a.strip())
    return new_body

def main():
    venues_data = load_venues()

    all_mdx = list(set(
        glob.glob(os.path.join(EVENTS_DIR, '**/*.mdx'), recursive=True) +
        glob.glob(os.path.join(EVENTS_DIR, '*.mdx'))
    ))

    to_expand = []
    for filepath in all_mdx:
        pre, fm, body = parse_mdx(filepath)
        if fm is None:
            continue
        if not is_upcoming(fm):
            continue
        if word_count(body) >= TARGET_WORDS:
            continue
        to_expand.append((filepath, pre, fm, body))

    to_expand.sort(key=lambda x: get_fm_value(x[2], 'pubDate') or 'zzz')

    total = len(to_expand)
    expanded = still_short = 0

    print(f'Processing {total} upcoming events under {TARGET_WORDS} words...')

    for filepath, pre, fm, body in to_expand:
        new_body = expand_body(fm, body, venues_data)
        new_wc = word_count(new_body)
        if new_wc >= TARGET_WORDS:
            write_mdx(filepath, pre, fm, f'\n\n{new_body.strip()}\n')
            expanded += 1
        else:
            still_short += 1

    print(f'Done. Expanded: {expanded}, Still short: {still_short}')

    if still_short > 0:
        print('\nStill under 200 words:')
        for filepath, pre, fm, body in to_expand:
            new_body = expand_body(fm, body, venues_data)
            if word_count(new_body) < TARGET_WORDS:
                title = get_fm_value(fm, 'title') or filepath
                place = get_place_tag(fm) or '—'
                print(f'  {word_count(new_body):3d}w  [{place}]  {title[:60]}')

if __name__ == '__main__':
    main()
