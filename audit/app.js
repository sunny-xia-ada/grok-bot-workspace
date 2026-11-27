
    (function () {
      var tabs = Array.prototype.slice.call(document.querySelectorAll('.tabs [role="tab"]'));
      var panels = Array.prototype.slice.call(document.querySelectorAll('[role="tabpanel"]'));
      var states = { tour: { desc: false, verified: false, query: '' }, release: { desc: true, group: 'all', query: '' }, closet: { desc: true, style: 'all', query: '' } };

      function activateTab(name) {
        tabs.forEach(function (tab) {
          var active = tab.getAttribute('data-tab') === name;
          tab.setAttribute('aria-selected', active ? 'true' : 'false');
          tab.setAttribute('tabindex', active ? '0' : '-1');
        });
        panels.forEach(function (panel) { panel.hidden = panel.id !== 'panel-' + name; });
      }
      tabs.forEach(function (tab, index) {
        tab.addEventListener('click', function () { activateTab(tab.getAttribute('data-tab')); });
        tab.addEventListener('keydown', function (event) {
          if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return;
          event.preventDefault();
          var next = (index + (event.key === 'ArrowRight' ? 1 : -1) + tabs.length) % tabs.length;
          tabs[next].focus(); activateTab(tabs[next].getAttribute('data-tab'));
        });
      });

      function refresh(type, preserveOrder) {
        var list = document.querySelector('[data-list="' + type + '"]');
        var items = Array.prototype.slice.call(list.querySelectorAll('[data-item]'));
        var state = states[type];
        if (!preserveOrder) items.sort(function (a, b) {
          if (type === 'closet') {
            var aVisual = a.getAttribute('data-visual') === 'true';
            var bVisual = b.getAttribute('data-visual') === 'true';
            if (aVisual !== bVisual) return aVisual ? -1 : 1;
            var aStage = (a.getAttribute('data-style') || '').split(' ').indexOf('stage') !== -1;
            var bStage = (b.getAttribute('data-style') || '').split(' ').indexOf('stage') !== -1;
            if (aStage !== bStage) return aStage ? -1 : 1;
          }
          var diff = a.getAttribute('data-date').localeCompare(b.getAttribute('data-date'));
          return state.desc ? -diff : diff;
        }).forEach(function (item) { list.appendChild(item); });
        var visible = 0;
        items.forEach(function (item) {
          var matchText = item.getAttribute('data-search').toLowerCase().indexOf(state.query) !== -1;
          var matchVerified = type !== 'tour' || !state.verified || item.getAttribute('data-verified') === 'true';
          var matchGroup = type !== 'release' || state.group === 'all' || item.getAttribute('data-group') === state.group;
          var matchStyle = type !== 'closet' || state.style === 'all' || (item.getAttribute('data-style') || '').split(' ').indexOf(state.style) !== -1;
          item.hidden = !(matchText && matchVerified && matchGroup && matchStyle);
          if (!item.hidden) visible += 1;
        });
        var count = document.querySelector('[data-count-for="' + type + '"]');
        if (count) count.textContent = visible + '  items';
        document.querySelector('[data-empty="' + type + '"]').hidden = visible !== 0;
      }

      var magazineBooks = {
        lisa: {
          artist: 'LISA  ·  SAWADIKA',
          pages: [
            { image: 'assets/img-01.jpg', alt: 'LISA"SaWaDiKa"look, a red-and-black leather boxing look visible head to toe and lace-up boots', source: 'https://www.youtube.com/watch?v=FyS5dAywkEo', title: ' red  black boxing full body', caption: ' red-and-black leather romper layered with boxing shorts, tall lace-up boots fully elongate the silhouette. ', tags: [' boxing spicy', ' Full-body look'] },
            { image: 'assets/img-07.jpg', alt: 'LISA"SaWaDiKa" red  black look side body lean at honk car  mid, romper, boxing shorts  and  boots complete  can see', source: 'https://www.youtube.com/watch?v=FyS5dAywkEo', title: ' honk car side body  full  scene', caption: ' the side pose still keeps, from the shoulders, a complete line from the waist to the boots silhouette, good for see red-and-black color blocking and leg proportions. ', tags: [' Thai high-street', ' whole looks  compared  example'] }
          ]
        },
        izna: {
          artist: 'izna  ·  DUMB HOT!',
          pages: [
            { image: 'assets/img-06.jpg', alt: 'izna"DUMB HOT!" pink purple room and green field two  group group Full-body look', source: 'https://youtu.be/_kxr2D8-tq8', title: ' two  group group Full-body look', caption: ' on  half  page  can see clear mini skirt, denim shorts  and  and knee boots, below  half  page  exhibit  show white loose top and denim bottoms  whole looks  compared  example. ', tags: ['Y2K cool and light spicy', ' full body group portrait'] },
            { image: 'assets/img-08.jpg', alt: 'izna"DUMB HOT!"Japan debut concept photos, members in white shirt, gray pleated skirt and pink a bow-tie preppy look', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/423d3ea1-98f8-470e-981a-88b1fb8c4d00/public', title: ' Japan debut preppy  style', caption: 'izna"DUMB HOT!"Japan debut concept photos  ·  white shirt a gray pleated skirt and pink bow-tie preppy look', tags: ['HANDLE WITH CARE', ' preppy  style'] },
            { image: 'assets/img-09.jpg', alt: 'izna"DUMB HOT!"MV wild outer group dance, members in white shirt, gray pleated skirt and pink a bow-tie preppy look', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/4e546518-d4fa-4663-ce24-3dc5a84ec200/public', title: ' wild outer preppy  style group dance', caption: 'izna"DUMB HOT!"MV visuals  ·  the same preppy look in an outdoor group-dance scene', tags: ['MV visuals', ' wild outer group dance'] },
            { image: 'assets/img-10.jpg', alt: 'izna Japan debut Showcase in person, 6  people  wear  white shirt  with  gray pleated skirt, pink tie and a bow school-uniform look, back after  large screen public fabric WHO DAT GIRL? in JAPAN tour information', source: 'https://img.jj-jj.net/wp-content/uploads/2226/09/08160047/0906-izna-photo-3-1024x683.jpg', title: ' Japan debut Showcase', caption: ' Japan debut Showcase in person——6  people  body  wear  white shirt  with  gray a pleated-skirt school-uniform look(pink tie/butterfly butterfly tie), back after  large screen public fabric "WHO DAT GIRL? in JAPAN" tour information, all members greet the audience with microphones. ', tags: [' school  outfit  style', ' Japan debut'] },
            { image: 'assets/img-11.jpg', alt: 'izna media photo calls during debut week, members  wear denim bustier top  pair with with  white pleated skirt, white trousers and white boots wave hand greeting', source: 'https://s.rbbtoday.com/imgs/p/hDN4m_UJPEFczM0wl2KIHdtO9kFAQ0P9REdG/1038617.jpg?vmode=default', title: ' debut  week media photos', caption: ' media photo calls during debut week——denim bustier top  pair with with  white pleated skirt/white trousers and white boots,  full  member wave hand greeting. ', tags: [' denim bustier', ' media photos'] }
          ]
        },
        kiiikiii: {
          artist: 'KiiiKiii  ·  POP OFF POP OFF',
          pages: [
            { image: 'assets/img-03.jpg', alt: 'KiiiKiii"Pop Off Pop Off" back return period concept photos,  one  name members squat at party space mid, gray-and-pink color block dress, wings accessories and platform light-up shoes, the look fully visible head to toe', source: 'https://theqoo.net/square/4305166902?%3Bdocument_srl=2747647606&%3Bpage=16&listStyle=viewer&m=1', title: ' the complete look in the party space', caption: ' still in a crouch complete keep hair accessory, wings, gray-and-pink color block dress and platform  send  light  shoes,  can  from  head  to  foot see clean and tidy looks  pair with with . ', tags: ['Y2K party', ' complete look'] }
          ]
        },
        kiss: {
          artist: 'KISS OF LIFE  ·  SWEAT',
          pages: [
            { image: 'assets/img-04.jpg', alt: 'KISS OF LIFE"SWEAT"  version MV rain group dance, colorful print slip, denim hot pants and lace-up knee-high boots', source: 'https://youtu.be/dsGK0HZZx1k', title: ' rain group dance', caption: ' colorful print slip, denim hot pants and knee-high boots, at wet  send and summer heat kept inside a cool-toned rain curtain. ', tags: [' summer   spicy', ' rain group dance'] },
            { image: 'assets/img-12.jpg', alt: 'KISS OF LIFE"SWEAT"concept photos, four members in colorful moto-street looks standing at moto car  before', source: 'https://kpopping.com/kpics/kiss-of-life-3rd-single-sweat-concept-photos', title: ' machine car  before group portrait', caption: ' green yellow cutout romper, rivets gray mini skirt, pink bustier with red mini skirt and chain  items  waist  bring, push the summer look toward moto-street. ', tags: [' machine car street', ' chain  items  waist  bring'] },
            { image: 'assets/img-13.jpg', alt: 'KISS OF LIFE"SWEAT" beach party concept photos, four members in bohemian print slips and fringe skirt', source: 'https://WWW.ALLKPOP.COM/article/2026/08/kiss-of-life-embrace-a-beach-party-concept-for-japanese-ep-sweat', title: ' beach party', caption: ' a bohemian print slip, fringe skirt and colorful cool shoes, the four-member look switches from street to a tropical courtyard. ', tags: [' beach party', ' bohemian'] },
            { image: 'assets/img-14.jpg', alt: 'KISS OF LIFE"SWEAT" dark  night concept photos, four members in metal-disc bustiers, fringe shorts  and  chain  items tie bring cool shoes', source: 'https://koreanindo.net/2026/07/21/kiss-of-life-bagikan-foto-konsep-pertama-untuk-sweat/', title: ' dark  night bohemian', caption: ' gold round photo bustier, fringe shorts and chain  items tie bring cool shoes, use reflective details to push a stronger music-festival mood. ', tags: [' gold round photo', ' fringe'] }
          ]
        },
        lesserafim: {
          artist: 'LE SSERAFIM  ·  MADE MY NIGHT',
          pages: [
            { image: 'assets/img-05.jpg', alt: 'LE SSERAFIM"YOU JUST MADE MY NIGHT"MV group dance, black a short look with silver metallic sheen dress shape become cyber look', source: 'https://www.youtube.com/watch?v=Y1Lah0BM0KQ', title: ' cyber night  group dance', caption: ' a dark base layered with silver metallic sheen, cropped silhouette, low-rise bottoms  and strong pose state  one on structure become cyber-pop. ', tags: ['cyber-pop', ' gold belong light luster'] },
            { image: 'assets/img-15.jpg', alt: 'LE SSERAFIM members Kazuha wearing a silver metallic sequin mini skirt and white  and knee boots  stand at shattered-glass cabin before', source: 'https://thehashtag.co.kr/%eb%a5%b4%ec%84%b8%eb%9d%bc%ed%95%8c-%ec%b9%b4%ec%a6%88%ed%95%98-%ec%8b%b1%ea%b8%80-2%ec%a7%91-%eb%a9%94%ec%9d%b4%eb%93%9c-%eb%a7%88%ec%9d%b4-%eb%82%98%ec%9d%b4%ed%8a%b8-2%ec%b0%b8-%eb%b9%84%ec%a3%bc%ec%96%bc-%ec%bd%98/', title: 'Kazuha  ·  full body', caption: ' a silver metallic sequin mini skirt layered over sheer long-sleeve, white knee-high boots in front of the shattered-glass cyber silhouette complete  pull  long. ', tags: ['CHEMICAL NIGHT', ' Full-body look'] },
            { image: 'assets/img-16.jpg', alt: 'LE SSERAFIM five members at in off-white in front of a cyber-city LED wall and beige  system stage  outfit group dance', source: 'https://www.tenasia.co.kr/article/2026091437774', title: ' milk white stage group portrait', caption: ' five members  use milk white and beige  system performance look, at in front of the cyber-city LED wall, forming a MV a softer set of layers. ', tags: ['performance', ' milk white  system'] },
            { image: 'assets/img-17.jpg', alt: 'LE SSERAFIM  night  scene group dance, the center member wears a silver slip dress,  its remaining members  wear black cropped top and shorts or trousers', source: 'https://kstyle.com/article.ksn?articleNo=2283826', title: ' black  silver  night  scene group dance', caption: ' the center silver slip dress becomes a reflective focal point,  its remaining black cropped top  with  shorts or trousers, a clear light-and-dark contrast. ', tags: ['MV  night  scene', ' black  silver  for  compared'] }
          ]
        }
      };
      /* Expand the swipe library with every locally verified image. Do not duplicate an image to inflate a book. */
      magazineBooks.kiiikiii.pages.unshift({
        image: 'assets/img-18.jpg',
        alt: 'KiiiKiii"Pop Off Pop Off"concept photos, one member in blue-and-white stripes top and pink bottoms,  with spikes hat  and  wings look',
        source: 'https://theqoo.net/square/4305166902?%3Bdocument_srl=2747647606&%3Bpage=16&listStyle=viewer&m=1',
        title: ' blue  pink party office part',
        caption: ' blue  white stripes, pink bottoms, spikes hat  and  wings accessories  all  very clear; leg  part   before  scene cover, so this page is clearly marked as a crop. ',
        tags: ['Y2K party', ' office part material']
      });
      magazineBooks.kiss.pages = magazineBooks.kiss.pages.slice(0, 3);
      magazineBooks.lesserafim.pages.push({
        image: 'assets/img-19.jpg',
        alt: 'LE SSERAFIM members Sakura wearing a silver futuristic mini skirt and white a full-body concept photo with boots',
        source: 'https://thehashtag.co.kr/%eb%a5%b4%ec%84%b8%eb%9d%bc%ed%95%8c-%ec%b9%b4%ec%a6%88%ed%95%98-%ec%8b%b1%ea%b8%80-2%ec%a7%91-%eb%a9%94%ec%9d%b4%eb%93%9c-%eb%a7%88%ec%9d%b4-%eb%82%98%ec%9d%b4%ed%8a%b8-2%ec%b0%b8-%eb%b9%84%ec%a3%bc%ec%96%bc-%ec%bd%98/',
        title: ' silver  white cyber full body',
        caption: ' a silver futuristic mini skirt, white boots and a cool-toned background forms a full vertical silhouette, good for see whole looks  compared  example. ',
        tags: ['CHEMICAL NIGHT', ' Full-body look']
      });
      magazineBooks.niziu = {
        artist: 'NiziU  ·  SOUR GRAPES',
        pages: [
          { image: 'assets/img-20.jpg', alt: 'NiziU"Sour Grapes"concept photos, nine members in a streetwear Full-body look sit around green sofa', source: 'https://www.allkpop.com/upload/2026/09/content/121845/1789253128-image.png', title: ' green sofa  nine  people group portrait', caption: 'NiziU"Sour Grapes"concept photos  ·  green sofa street  style Full-body look(9  people)', tags: [' the first Korean mini album', ' nine  people group portrait'] },
          { image: 'assets/img-21.jpg', alt: 'NiziU members Rima  wear orange collage  top, brown mini skirt and black a full-body concept photo with boots', source: 'https://www.allkpop.com/upload/2026/09/content/121838/1789252739-image.png', title: 'Rima  ·  orange brown full body', caption: 'NiziU"Sour Grapes"concept photos  ·  orange collage  top  with brown  skirt  black  boots (Rima)', tags: ['Rima', ' Full-body look'] },
          { image: 'assets/img-22.jpg', alt: 'NiziU a nighttime crosswalk concept group photo, 9  people   black  system look  out mirror,  mid center members  wear white ruffle side  long  skirt, a full-body view from above', source: 'https://0.soompi.io/wp-content/uploads/2026/09/09060826/NiziU_79dd32.jpg', title: ' freckle horse  line  black  night group portrait', caption: ' a nighttime crosswalk concept group photo——9  people   black  system look  out mirror (leather  top, knit, lace, leather  pants  wait),  mid center members  one  items white ruffle side  long  skirt  tap eye, a full-body view from above. ', tags: [' black  system', ' nine  people group portrait'] }
        ]
      };
      magazineBooks.meovv = {
        artist: 'MEOVV  ·  GO HARD',
        pages: [
          { image: 'assets/img-23.jpg', alt: 'MEOVV"GO HARD"teaser  near  scene, members wearing black tulle veil and beret', source: 'https://www.youtube.com/watch?v=tGragtYHmz0', title: ' tulle veil  near  scene', caption: ' black tulle veil and beret  can see clear dark school  outfit concept; this page is close-up material. ', tags: ['preppy goth', ' near  scene material'] },
          { image: 'assets/img-24.jpg', alt: 'MEOVV members  sit at stairs on,  wear black beret, suit outerwear, mini skirt,  knee thin  socks and square buckle Mary Janes shoes', source: 'https://www.allkpop.com/upload/2026/10/content/071209/1791389392-image.png', title: ' stairs school  outfit full body', caption: '2026-10-08 school  outfit concept photos: black beret, suit outerwear and mini skirt,  pair with with  black  knee thin  socks  and square buckle Mary Janes shoes. ', tags: [' dark school  outfit', ' Full-body look'] },
          { image: 'assets/img-25.jpg', alt: 'MEOVV members standing by the stair rail,  wear black beret, suit, white shirt, tie  and  lace  side pleats mini skirt', source: 'https://www.allkpop.com/upload/2026/10/content/071210/1791389403-image.png', title: ' hold hand beside preppy look', caption: ' concept photos from the same school-uniform series: black beret and suit  layer  white shirt, black tie, pleats mini skirt   lace  side  collect tail. ', tags: ['preppy goth', ' preppy look'] }
        ]
      };
      magazineBooks.nmixx = {
        artist: 'NMIXX  ·  STRANGE MUSE',
        pages: [
          { image: 'assets/img-26.jpg', alt: 'NMIXX"Strange Muse"concept photos, members   black cat ear send  style, thin sheer top  and  silver ring presents dark look', source: 'https://iimages4k.com/?pid=631981760246548330', title: ' dark accessories  near  scene', caption: ' cat ear send  style, black thin sheer, silver ring  and  long gloves fine festival clear,  but is not full body photo. ', tags: [' dark romantic', ' near  scene material'] },
          { image: 'assets/img-27.jpg', alt: 'NMIXX six members on a concrete staircase, Kyujin drawing a glowing crystal bow, members  wear  black  skirt, floral skirt, plaid skirt and wide-leg pants', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/e48f24b6-7450-4624-2fb3-dfe740a36b00/public', title: ' water crystal-bow staircase group portrait', caption: ' official 6th Mini-Album concept photos: Kyujin drawing a glowing crystal bow,  six  people   black  skirt, floral skirt, plaid skirt and wide-leg pants  each self become  looks. ', tags: [' official concept photos', ' six  people group portrait'] },
          { image: 'assets/img-28.jpg', alt: 'NMIXX  six  people squat sit at concrete days bridge on,  wear and the same set of looks as the crystal-bow concept photos', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/19aed1a6-a0b4-4f49-80e9-468c32cc7200/public', title: ' days runway-crouch group portrait', caption: ' the same official concept look restaged in a runway crouch,  can   for  photo  black  skirt, floral skirt, plaid skirt and wide-leg pants  group layer  times. ', tags: [' official concept photos', ' same  looks look'] }
        ]
      };
      magazineBooks.illit = {
        artist: 'ILLIT  ·  BREAK EVEN',
        pages: [
          { image: 'assets/img-29.jpg', alt: 'ILLIT"BREAK EVEN"concept  photo group near  scene, four members in cool-toned preppy looks see  toward mirror head', source: 'https://www.youtube.com/watch?v=JIbxXHEKuVA', title: ' cold   preppy group portrait', caption: ' cold   tone, plaid and uniform silhouette  build stand dark grunge × preppy mood; this frame is a group close-up. ', tags: ['dark grunge', ' group near  scene'] },
          { image: 'assets/img-30.jpg', alt: 'ILLIT   Yunah, Minju, Wonhee, Iroha  wear purple cardigan, yellow green shirt skirt and light blue outerwear, at holding a to-do list and receipt props in front of a sticky-note whiteboard', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/8e7f7516-3b59-4217-45d2-8c94227e5f00/public', title: 'Admin Night colorful together shadow', caption: 'GLLIT  version Admin Night concept: purple cardigan, yellow green shirt skirt  and  light blue outerwear,  pair with with to-do list,  small  ticket props and sticky notes white board. ', tags: ['GLLIT  version', 'Admin Night'] }
        ]
      };
      magazineBooks.ive = {
        artist: 'IVE  ·  LOOKS CAN KILL',
        pages: [
          { image: 'assets/img-31.jpg', alt: 'IVE three members each wear a custom superhero mask and fitted play outfit,  place orange , yellow  and  blue in the triptych in the background', source: 'https://www.allkpop.com/upload/2026/10/content/031847/1791067652-image.png', title: ' a superhero triptych', caption: ' this  back return period superhero concept: three members each wear a custom mask and fitted play outfit, orange, yellow, a solid blue background sharpens the role contrast. ', tags: ['superhero', ' three joined collage image'] },
          { image: 'assets/img-32.jpg', alt: 'IVE"Looks Can Kill"Girl Hero concept photos,  six  people pink back scene group portrait, each in a signature-color superhero look, wear side tool and  long gloves', source: 'https://www.allkpop.com/article/2026/10/ive-unveils-vibrant-girl-hero-concept-photos-for-upcoming-looks-can-kill-ep', title: 'Girl Hero pink curtain group portrait', caption: '"Looks Can Kill"EP Girl Hero concept photos: a six-member signature-color superhero look,  side tool and  long gloves  system  one  team team don’t, pink back scene  six  people group portrait. source: allkpop coverage. ', tags: ['Girl Hero', ' six  people group portrait'] },
          { image: 'assets/img-33.jpg', alt: 'IVE"Looks Can Kill"Girl Hero concept photos,  six  people white back scene different  stand  spots, members hand hold side tool, in signature-color superhero looks and  long gloves', source: 'https://www.allkpop.com/article/2026/10/ive-unveils-vibrant-girl-hero-concept-photos-for-upcoming-looks-can-kill-ep', title: 'Girl Hero white curtain group shadow', caption: '"Looks Can Kill"EP Girl Hero concept photos: white back scene different  stand  spots, members hand hold side tool, signature  look and  long gloves continuing the superhero concept. source: allkpop coverage. ', tags: ['Girl Hero', ' hand hold side tool'] },
          { image: 'assets/img-34.jpg', alt: 'IVE members Liz  "Looks Can Kill"Hero Comics look  many grid collage stick: black short top  with treasure blue  waist  bring, black wide-leg pants and treasure blue wrist bring, hand holding a fork prop, back scene  for bullseye and training event', source: 'https://www.allkpop.com/upload/2026/10/content/150132/1792042379-1.jpg', title: 'Liz  ·  Hero Comics collage stick', caption: 'Liz — "Looks Can Kill""Hero Comics"look  many grid collage stick: black short top  with treasure blue  waist  bring, black wide-leg pants, treasure blue wrist bring, fork prop and bullseye on the back scene, hero preppy training theme(2026-10-14 Starship public   Hero Comics  system  list). ', note: ' note: this image itself is a multi-panel collage—— same  one  looks look, multiple frames combined into one grid, is not  single  photos photos; so it is included only as one complete page,  not take apart open tailor become  many  page. ', tags: ['Hero Comics', 'Liz', ' many grid collage stick'] }
        ]
      };
      magazineBooks.soyeon = {
        artist: 'SOYEON  ·  TOESA',
        pages: [
          { image: 'assets/img-35.jpg', alt: 'SOYEON"I am gonna TOESA"office concept image,  people on the back for mirror head raise on  pairs arm, pink  white sash bring and handle public table can see', source: 'https://www.mnetplus.world/media/en/videos/6aa28ca295e7cd129e6eaf10', title: ' office resign concept', caption: ' pink  white sash bring, the work-station and raised-arm pose"office resign"narrate matter  put  enter visuals; currently not a full frontal full-body photo. ', tags: [' office-rebellious', ' concept office part'] },
          { image: 'assets/img-36.jpg', alt: 'SOYEON"I’m gonna TOESA"office concept photos,  wear  white  skirt and pink sash bring  stand at handle public  area', source: 'https://www.allkpop.com/upload/2026/09/content/031123/1788449039-image.png', title: ' white  skirt office look', caption: 'SOYEON"I’m gonna TOESA"concept photos  ·  white  skirt with  pink sash bring office look', tags: [' office-rebellious', ' white  skirt look'] },
          { image: 'assets/img-37.jpg', alt: 'SOYEON"I’m gonna TOESA" vertical composition image concept photos, the pink-and-white office is shown in full theme Full-body look', source: 'https://www.allkpop.com/upload/2026/09/content/031123/1788449035-image.png', title: ' vertical composition image full body', caption: 'SOYEON"I’m gonna TOESA"concept photos  ·  vertical composition image Full-body look', tags: ['What a Wonderful Life', ' Full-body look'] },
          { image: 'assets/img-38.jpg', alt: 'SOYEON TOESA  back return period interview write  truly, white long-sleeve dress  with  black wave roll side, hair tie and wide  hand bracelet, boots, green lights cage light  shadow back scene', source: 'https://www.allkpop.com/upload/2026/09/content/070404/1788768249-soyeon-interview-soyeon-green-lanterns.jpg', title: ' green  lights cage interview write  truly', caption: 'TOESA  back return period interview write  truly——white long-sleeve dress  with  black wave roll side, hair tie and wide  hand bracelet, boots, green lights cage light  shadow back scene. ', tags: [' interview write  truly', ' white dress'] },
          { image: 'assets/img-39.jpg', alt: 'SOYEON 2026  year 9   TOESA announce send  period stage look, light blue short  pull  chain tank  with  navy low-rise ink-splash wide-leg jeans and black wide  waist  bring, full body complete', source: 'https://withnews.co.kr/wp-content/uploads/2026/09/coach-disena-un-look-exclusivo-para-soyeon-de-gi-dle-en-su-g-es.webp', title: ' light blue tank stage full body', caption: '2026  year 9   TOESA announce send  period stage look——light blue short  pull  chain tank  with  navy low-rise ink-splash wide-leg jeans, black wide  waist  bring, Full-body look complete. ', tags: [' stage look', ' wide-leg jeans'] }
        ]
      };
      /* music-show stage follow plus  page (2026-10-25):  each  this at original has  page  side  after follow plus, image  photo even already pre-check ( can open,  for  image  photo, full body stage look and  describe era matches).  */
      magazineBooks.ive.pages.push({
        image: 'assets/img-40.jpg',
        alt: 'IVE"Looks Can Kill"Show! Music Core 2026-10-24 stage,  six  name members  wear  black and dark gray long-sleeve top, mini skirt and  knee boots   Full-body look',
        source: 'https://www.youtube.com/watch?v=gqSZzFjPl2U',
        title: 'Music Core  ·  black  gray Hero full body',
        caption: 'Show! Music Core music-show stage(2026-10-24)——black/dark gray hero  style: long-sleeve top + mini skirt +  knee boots, the six-member look is visible full-body. this page image  photo  for MBCkpop FullCam thumbnail, left below  corner  has  text  letters, audience silhouettes along the bottom edge,  but  outfit  pack full body  can see. ',
        tags: [' music-show stage', 'Music Core', ' Full-body look']
      });
      magazineBooks.nmixx.pages.push({
        image: 'assets/img-41.jpg',
        alt: 'NMIXX"Birthday Wish"M Countdown 2026-10-22 first stage, members  wear loose ripped jeans and print short top   Full-body look',
        source: 'https://pbs.twimg.com/media/HQOVmuiboAA3-Fg?format=jpg&name=orig',
        title: 'M Countdown  ·  ripped denim full body',
        caption: 'M Countdown(M2 fancam still) ·  2026-10-22 first stage——loose ripped jeans + print short top, yellow blue color story and graffiti stage back scene, Full-body look complete. ',
        tags: [' music-show stage', 'M Countdown', ' Full-body look']
      });
      magazineBooks.meovv.pages.push({
        image: 'assets/img-42.jpg',
        alt: 'MEOVV"GO HARD"Show! Music Core 2026-10-17 stage,  five  name members  wear sequins shorts, ride ok jacket and boots   Full-body look',
        source: 'https://www.youtube.com/watch?v=dDp7gAbgFpc',
        title: 'Music Core 10/17  ·  sequins ride ok full body',
        caption: 'Show! Music Core music-show stage(2026-10-17)——sequins shorts + ride ok jacket + boots, five members Full-body look complete. (MBCkpop FullCam thumbnail, left below corner has program text)',
        tags: [' music-show stage', 'Music Core', ' Full-body look']
      });
      magazineBooks.meovv.pages.push({
        image: 'assets/img-43.jpg',
        alt: 'MEOVV"GO HARD"Show! Music Core 2026-10-24 stage, five members in red-and-black racing leather pants and black short top   Full-body look',
        source: 'https://www.youtube.com/watch?v=xnxW8vUgpSE',
        title: 'Music Core 10/24  ·  red  black race car full body',
        caption: 'Show! Music Core music-show stage(2026-10-24)——red  black race car  leather  pants + black short top, red curtain stage  before five members Full-body look complete. (MBCkpop FullCam thumbnail, left below corner has program text)',
        tags: [' music-show stage', 'Music Core', ' Full-body look']
      });
      magazineBooks.niziu.pages.push({
        image: 'assets/img-44.jpg',
        alt: 'NiziU"Sour Grapes"Show Champion 2026-10-07 stage, members in white shirt,  saved teal leather  horse armor and  hundred pleat mini skirt',
        source: 'https://cdn.livedoor.jp/kstyle/9c97dec61795befb60d51c6df5663858.jpg/r.580x0',
        title: 'Show Champion  ·  leather  horse armor pleated skirt',
        caption: 'Show Champion music-show stage(2026-10-07)——white shirt +  saved teal leather  horse armor +  hundred pleat mini skirt, the preppy look is visible as a full set. ',
        note: ' note: visuals below edge cut to  boots opening on side, shoes footwear not  enter mirror; white shirt, leather  horse armor and pleated skirt complete  can see. ',
        tags: [' music-show stage', 'Show Champion']
      });
      magazineBooks.lesserafim.pages.push({
        image: 'assets/img-45.jpg',
        alt: 'LE SSERAFIM"Made My Night"Inkigayo 2026-09-20 stage,  five  name members  wear  pink  color short top and white mini skirt   Full-body look',
        source: 'https://oppastore.com/cdn/shop/articles/HSq_RT8awAE1G2R_e2ceaeee-b30d-4428-a7e4-51e3914f3303.jpg?crop=center&height=788&v=1789921589&width=1400',
        title: 'Inkigayo  ·  pink  color  white  skirt full body',
        caption: 'Inkigayo music-show stage(2026-09-20)——pink  color short top + white mini skirt, five members on a neon-city stage Full-body look complete. ',
        tags: [' music-show stage', 'Inkigayo', ' Full-body look']
      });
      /* KiiiKiii music-show stage follow plus  page (2026-10-25): at original has  2 page  after follow plus, image  photo even already pre-check ( can open,  for  image  photo, full body stage look and  describe event  times matches).  */
      magazineBooks.kiiikiii.pages.push({
        image: 'assets/img-46.jpg',
        alt: 'KiiiKiii"Pop Off Pop Off"Inkigayo 2026-08-23 stage,  five  name members  wear stripes, purple, sea military blue and pink Y2K polo dress   Full-body look',
        source: 'https://www.youtube.com/watch?v=phQXJ6LAFSA',
        title: 'Inkigayo 8/23  ·  Polo dress full body',
        caption: 'SBS Inkigayo FullCam(2026-08-23)——Y2K polo dress look: stripes, purple, sea military blue and pink polo dress  with colorful tie bring and platform sneakers, five members Full-body look complete. (SBS Kpop FullCam thumbnail, left below corner has program text)',
        tags: [' music-show stage', 'Inkigayo', ' Full-body look']
      });
      magazineBooks.kiiikiii.pages.push({
        image: 'assets/img-47.jpg',
        alt: 'KiiiKiii"Pop Off Pop Off"M Countdown 2026-08-27 stage,  five  name members  wear print T shirt, short top and mini skirt   Full-body look',
        source: 'https://www.youtube.com/watch?v=VgtQXXpoSxk',
        title: 'M Countdown 8/27  ·  print T shirt full body',
        caption: 'M Countdown(M2 fancam)(2026-08-27)——print T shirt look:  letters mother print T shirt and short top  with mini skirt, shorts, the member on the right wears a purple ruffled mini dress, five members Full-body look complete. (M2 MPD straight shoot thumbnail, left below corner has program text)',
        tags: [' music-show stage', 'M Countdown', ' Full-body look']
      });
      magazineBooks.kiiikiii.pages.push({
        image: 'assets/img-48.jpg',
        alt: 'KiiiKiii"Pop Off Pop Off"Inkigayo 2026-08-30 stage, five members in low-rise flares jeans and Y2K top   Full-body look',
        source: 'https://www.youtube.com/watch?v=ksw_m5-TrBg',
        title: 'Inkigayo 8/30  ·  denim set full body',
        caption: 'SBS Inkigayo FullCam(2026-08-30)——Y2K denim set look: low-rise flares jeans  with  pink off-shoulder top, light blue tank, silver halter top, leopard print and gold top, five members Full-body look complete. (SBS Kpop FullCam thumbnail, left below corner has program text)',
        tags: [' music-show stage', 'Inkigayo', ' Full-body look']
      });
      /* " find  category like style"Search lyrics: the core idea extracted from each photo page item/style(English text), indexed by image filename. 
         Lewkin  use relatively specific   lyrics  group; Musinsa Search almost no results for longer phrases, only use 1   verify heart item lyrics
         ( most  many 2   lyrics, limited to mary janes / cargo pants  this  category regular lyrics  group).  */
      var magazineShopKeywords = {
        'assets/img-01.jpg': 'red leather boxing shorts',
        'assets/img-07.jpg': 'leather bodysuit lace-up boots',
        'assets/img-06.jpg': 'ruffle mini skirt boots',
        'assets/img-08.jpg': 'white shirt pleated skirt',
        'assets/img-09.jpg': 'school uniform pleated skirt',
        'assets/img-10.jpg': 'white shirt pink necktie',
        'assets/img-11.jpg': 'denim tube top skirt',
        'assets/img-18.jpg': 'stripe top pink skirt',
        'assets/img-03.jpg': 'colorblock dress platform shoes',
        'assets/img-04.jpg': 'colorful camisole denim shorts',
        'assets/img-12.jpg': 'studded skirt chain belt',
        'assets/img-13.jpg': 'boho print fringe skirt',
        'assets/img-14.jpg': 'metal disc fringe shorts',
        'assets/img-05.jpg': 'silver metallic crop top',
        'assets/img-15.jpg': 'silver sequin mini dress',
        'assets/img-16.jpg': 'cream beige stage outfit',
        'assets/img-17.jpg': 'silver slip dress black',
        'assets/img-19.jpg': 'silver futuristic mini dress',
        'assets/img-20.jpg': 'street style denim outfit',
        'assets/img-21.jpg': 'orange top brown skirt',
        'assets/img-22.jpg': 'white ruffle dress black',
        'assets/img-23.jpg': 'black beret veil',
        'assets/img-24.jpg': 'black blazer mary janes',
        'assets/img-25.jpg': 'blazer shirt tie skirt',
        'assets/img-26.jpg': 'black sheer top gloves',
        'assets/img-27.jpg': 'plaid skirt wide pants',
        'assets/img-28.jpg': 'floral dress plaid skirt',
        'assets/img-29.jpg': 'plaid preppy school uniform',
        'assets/img-30.jpg': 'purple cardigan shirt dress',
        'assets/img-31.jpg': 'superhero mask bodysuit',
        'assets/img-32.jpg': 'superhero mask long gloves',
        'assets/img-33.jpg': 'superhero costume long gloves',
        'assets/img-34.jpg': 'black crop wide pants',
        'assets/img-35.jpg': 'pink sash office look',
        'assets/img-36.jpg': 'white dress pink sash',
        'assets/img-37.jpg': 'white pink two-piece set',
        'assets/img-38.jpg': 'white dress black trim',
        'assets/img-39.jpg': 'blue cropped vest jeans',
        'assets/img-40.jpg': 'black long sleeve crop top mini skirt set',
        'assets/img-41.jpg': 'baggy ripped jeans',
        'assets/img-42.jpg': 'rider jacket',
        'assets/img-43.jpg': 'red leather pants',
        'assets/img-44.jpg': 'pleated mini skirt',
        'assets/img-45.jpg': 'white mini skirt',
        'assets/img-46.jpg': 'pink polo mini dress',
        'assets/img-47.jpg': 'purple ruffled mini dress',
        'assets/img-48.jpg': 'low-rise flared jeans'
      };
      /* Musinsa special use  short  lyrics:  each  page  only keep 1   most  verify heart  item lyrics,  go drop color/material/style  fix accessory and  many item group together.  */
      var magazineMusinsaKeywords = {
        'assets/img-01.jpg': 'shorts',
        'assets/img-07.jpg': 'bodysuit',
        'assets/img-06.jpg': 'skirt',
        'assets/img-08.jpg': 'skirt',
        'assets/img-09.jpg': 'skirt',
        'assets/img-10.jpg': 'shirt',
        'assets/img-11.jpg': 'top',
        'assets/img-18.jpg': 'top',
        'assets/img-03.jpg': 'dress',
        'assets/img-04.jpg': 'camisole',
        'assets/img-12.jpg': 'skirt',
        'assets/img-13.jpg': 'skirt',
        'assets/img-14.jpg': 'shorts',
        'assets/img-05.jpg': 'top',
        'assets/img-15.jpg': 'dress',
        'assets/img-16.jpg': 'shorts',
        'assets/img-17.jpg': 'dress',
        'assets/img-19.jpg': 'dress',
        'assets/img-20.jpg': 'jeans',
        'assets/img-21.jpg': 'top',
        'assets/img-22.jpg': 'dress',
        'assets/img-23.jpg': 'beret',
        'assets/img-24.jpg': 'blazer',
        'assets/img-25.jpg': 'blazer',
        'assets/img-26.jpg': 'top',
        'assets/img-27.jpg': 'skirt',
        'assets/img-28.jpg': 'dress',
        'assets/img-29.jpg': 'tie',
        'assets/img-30.jpg': 'cardigan',
        'assets/img-31.jpg': 'bodysuit',
        'assets/img-32.jpg': 'gloves',
        'assets/img-33.jpg': 'gloves',
        'assets/img-34.jpg': 'pants',
        'assets/img-35.jpg': 'top',
        'assets/img-36.jpg': 'dress',
        'assets/img-37.jpg': 'dress',
        'assets/img-38.jpg': 'dress',
        'assets/img-39.jpg': 'vest',
        'assets/img-40.jpg': 'skirt',
        'assets/img-41.jpg': 'jeans',
        'assets/img-42.jpg': 'jacket',
        'assets/img-43.jpg': 'pants',
        'assets/img-44.jpg': 'skirt',
        'assets/img-45.jpg': 'skirt',
        'assets/img-46.jpg': 'dress',
        'assets/img-47.jpg': 'skirt',
        'assets/img-48.jpg': 'jeans'
      };
      var magazineState = { book: 'ive', page: 0 };
      var magImage = document.querySelector('[data-mag-image]');
      var magStage = document.querySelector('[data-mag-stage]');
      var magTitle = document.querySelector('[data-mag-title]');
      var magCaption = document.querySelector('[data-mag-caption]');
      var magNote = document.querySelector('[data-mag-note]');
      var magKicker = document.querySelector('[data-mag-kicker]');
      var magFolio = document.querySelector('[data-mag-folio]');
      var magStatus = document.querySelector('[data-mag-status]');
      var magTags = document.querySelector('[data-mag-tags]');
      var magSource = document.querySelector('[data-mag-source]');
      var magMusinsa = document.querySelector('[data-mag-musinsa]');
      var magLewkin = document.querySelector('[data-mag-lewkin]');
      var magPrev = document.querySelector('[data-mag-prev]');
      var magNext = document.querySelector('[data-mag-next]');

      function renderMagazine() {
        var book = magazineBooks[magazineState.book];
        var page = book.pages[magazineState.page];
        magImage.src = page.image;
        magImage.alt = page.alt;
        magImage.style.objectPosition = '50% 50%';
        magImage.style.transform = 'none';
        magKicker.textContent = book.artist;
        magTitle.textContent = page.title;
        magCaption.textContent = page.caption;
        if (page.note) { magNote.textContent = page.note; magNote.hidden = false; } else { magNote.textContent = ''; magNote.hidden = true; }
        magFolio.textContent = String(magazineState.page + 1).padStart(2, '0');
        magStatus.textContent = (magazineState.page + 1) + ' / ' + book.pages.length;
        magSource.href = page.source;
        var shopKeyword = encodeURIComponent(magazineShopKeywords[page.image] || '');
        var musinsaKeyword = encodeURIComponent(magazineMusinsaKeywords[page.image] || '');
        magMusinsa.href = 'https://global.musinsa.com/us/search?gender=F&keyword=' + musinsaKeyword + '&sortCode=POPULAR';
        magLewkin.href = 'https://lewkin.com/search?q=' + shopKeyword;
        magTags.innerHTML = '';
        page.tags.forEach(function (tag) {
          var span = document.createElement('span');
          span.className = 'style-tag';
          span.textContent = tag;
          magTags.appendChild(span);
        });
        magPrev.disabled = magazineState.page === 0;
        magNext.disabled = magazineState.page === book.pages.length - 1;
        Array.prototype.slice.call(document.querySelectorAll('[data-mag-book]')).forEach(function (button) {
          button.setAttribute('aria-selected', button.getAttribute('data-mag-book') === magazineState.book ? 'true' : 'false');
        });
      }
      function turnMagazine(delta) {
        var length = magazineBooks[magazineState.book].pages.length;
        magazineState.page = Math.max(0, Math.min(length - 1, magazineState.page + delta));
        renderMagazine();
      }
      magPrev.addEventListener('click', function () { turnMagazine(-1); });
      magNext.addEventListener('click', function () { turnMagazine(1); });
      Array.prototype.slice.call(document.querySelectorAll('[data-mag-book]')).forEach(function (button) {
        button.addEventListener('click', function () {
          magazineState.book = button.getAttribute('data-mag-book');
          magazineState.page = 0;
          renderMagazine();
        });
      });
      magStage.addEventListener('keydown', function (event) {
        if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
          event.preventDefault();
          turnMagazine(event.key === 'ArrowRight' ? 1 : -1);
        }
      });
      var touchStartX = 0;
      magStage.addEventListener('touchstart', function (event) { touchStartX = event.changedTouches[0].clientX; }, { passive: true });
      magStage.addEventListener('touchend', function (event) {
        var distance = event.changedTouches[0].clientX - touchStartX;
        if (Math.abs(distance) > 45) turnMagazine(distance < 0 ? 1 : -1);
      }, { passive: true });
      renderMagazine();

      Object.keys(states).forEach(function (type) {
        var tools = document.querySelector('[data-tools="' + type + '"]');
        tools.querySelector('.search').addEventListener('input', function (event) { states[type].query = event.target.value.trim().toLowerCase(); refresh(type); });
        var sorter = tools.querySelector('[data-sort]');
        if (sorter) sorter.addEventListener('click', function (event) {
          states[type].desc = !states[type].desc;
          event.currentTarget.textContent = type === 'tour' ? (states[type].desc ? ' date:  far →  near' : ' date:  near →  far') : (states[type].desc ? ' date:  new →  vintage' : ' date:  vintage →  new');
          refresh(type);
        });
        var verified = tools.querySelector('[data-verified-only]');
        if (verified) verified.addEventListener('click', function () { states[type].verified = !states[type].verified; verified.setAttribute('aria-pressed', states[type].verified ? 'true' : 'false'); refresh(type); });
        Array.prototype.slice.call(tools.querySelectorAll('[data-group]')).forEach(function (button) {
          button.addEventListener('click', function () {
            states[type].group = button.getAttribute('data-group');
            Array.prototype.slice.call(tools.querySelectorAll('[data-group]')).forEach(function (item) { item.setAttribute('aria-pressed', item === button ? 'true' : 'false'); });
            refresh(type);
          });
        });
        Array.prototype.slice.call(tools.querySelectorAll('[data-style]')).forEach(function (button) {
          button.addEventListener('click', function () {
            states[type].style = button.getAttribute('data-style');
            Array.prototype.slice.call(tools.querySelectorAll('[data-style]')).forEach(function (item) { item.setAttribute('aria-pressed', item === button ? 'true' : 'false'); });
            refresh(type);
          });
        });
      });
      Object.keys(states).forEach(function (type) { refresh(type); });

      /* stage recap:  one   Search the filter applies to both recap sections at once( press  song  hand / song title match with  ok  inside All  text  letters).  */
      var stageSearch = document.querySelector('[data-stage-search]');
      var stageArchives = Array.prototype.slice.call(document.querySelectorAll('#panel-stage .stage-archive'));
      var stageEmpty = document.querySelector('[data-stage-empty]');
      var stageCount = document.querySelector('[data-stage-count]');
      function filterStages() {
        var query = stageSearch.value.trim().toLowerCase();
        var visible = 0;
        stageArchives.forEach(function (archive) {
          var archiveVisible = 0;
          Array.prototype.slice.call(archive.querySelectorAll('.stage-row')).forEach(function (row) {
            var match = !query || row.textContent.toLowerCase().indexOf(query) !== -1;
            row.hidden = !match;
            if (match) archiveVisible += 1;
          });
          archive.hidden = archiveVisible === 0;
          visible += archiveVisible;
        });
        stageEmpty.hidden = visible !== 0;
        stageCount.textContent = visible + '  event';
      }
      stageSearch.addEventListener('input', filterStages);
    }());
  