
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
        if (count) count.textContent = visible + ' 条';
        document.querySelector('[data-empty="' + type + '"]').hidden = visible !== 0;
      }

      var magazineBooks = {
        lisa: {
          artist: 'LISA · SAWADIKA',
          pages: [
            { image: 'assets/img-01.jpg', alt: 'LISA《SaWaDiKa》造型，从头到脚可见红黑皮革拳击装与系带长靴', source: 'https://www.youtube.com/watch?v=FyS5dAywkEo', title: '红黑拳击全身', caption: '红黑皮革连体衣叠拳击短裤，长筒系带靴把整套比例完整拉长。', tags: ['拳击辣妹', '全身造型'] },
            { image: 'assets/img-07.jpg', alt: 'LISA《SaWaDiKa》红黑造型侧身倚在嘟嘟车中，连体衣、拳击短裤和长靴完整可见', source: 'https://www.youtube.com/watch?v=FyS5dAywkEo', title: '嘟嘟车侧身全景', caption: '侧身姿态仍保留从肩部、腰线到长靴的完整轮廓，适合看红黑拼色和腿部比例。', tags: ['泰式高街', '整套比例'] }
          ]
        },
        izna: {
          artist: 'izna · DUMB HOT!',
          pages: [
            { image: 'assets/img-06.jpg', alt: 'izna《DUMB HOT!》粉紫房间与绿色田野两组群体全身造型', source: 'https://youtu.be/_kxr2D8-tq8', title: '两组群体全身造型', caption: '上半页能看清迷你裙、牛仔短裤和及膝靴，下半页展示白色宽松上衣与牛仔下装的整套比例。', tags: ['Y2K 清凉辣妹', '全身群像'] },
            { image: 'assets/img-08.jpg', alt: 'izna《DUMB HOT!》日本出道概念照，成员穿白衬衫、灰百褶裙与粉色领结的学院风造型', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/423d3ea1-98f8-470e-981a-88b1fb8c4d00/public', title: '日本出道学院风', caption: 'izna《DUMB HOT!》日本出道概念照 · 白衬衫灰百褶裙粉领结学院风造型', tags: ['HANDLE WITH CARE', '学院风'] },
            { image: 'assets/img-09.jpg', alt: 'izna《DUMB HOT!》MV 野外群舞，成员穿白衬衫、灰百褶裙与粉色领结的学院风造型', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/4e546518-d4fa-4663-ce24-3dc5a84ec200/public', title: '野外学院风群舞', caption: 'izna《DUMB HOT!》MV 画面 · 同款学院风造型野外群舞场景', tags: ['MV 画面', '野外群舞'] },
            { image: 'assets/img-10.jpg', alt: 'izna 日本出道 Showcase 现场，6 人穿白衬衫配灰色百褶裙、粉色领带与蝴蝶结的校服风造型，背后大屏公布 WHO DAT GIRL? in JAPAN 巡演信息', source: 'https://img.jj-jj.net/wp-content/uploads/2226/09/08160047/0906-izna-photo-3-1024x683.jpg', title: '日本出道 Showcase', caption: '日本出道 Showcase 现场——6 人身穿白衬衫配灰色百褶裙校服风造型（粉色领带/蝴蝶结），背后大屏公布 “WHO DAT GIRL? in JAPAN” 巡演信息，全员手持话筒向观众问候。', tags: ['校服风', '日本出道'] },
            { image: 'assets/img-11.jpg', alt: 'izna 出道周媒体拍照环节，成员穿牛仔抹胸上衣搭配白色百褶裙、白色长裤与白色长靴挥手致意', source: 'https://s.rbbtoday.com/imgs/p/hDN4m_UJPEFczM0wl2KIHdtO9kFAQ0P9REdG/1038617.jpg?vmode=default', title: '出道周媒体拍照', caption: '出道周媒体拍照环节——牛仔抹胸上衣搭配白色百褶裙/白色长裤与白色长靴，全员挥手致意。', tags: ['牛仔抹胸', '媒体拍照'] }
          ]
        },
        kiiikiii: {
          artist: 'KiiiKiii · POP OFF POP OFF',
          pages: [
            { image: 'assets/img-03.jpg', alt: 'KiiiKiii《Pop Off Pop Off》回归期概念照，一名成员蹲在派对空间中，灰粉拼色连衣裙、翅膀配饰与厚底发光鞋从头到脚完整可见', source: 'https://theqoo.net/square/4305166902?%3Bdocument_srl=2747647606&%3Bpage=16&listStyle=viewer&m=1', title: '派对空间完整造型', caption: '蹲姿仍完整保留发饰、翅膀、灰粉拼色连衣裙与厚底发光鞋，能从头到脚看清整套搭配。', tags: ['Y2K 派对', '完整造型'] }
          ]
        },
        kiss: {
          artist: 'KISS OF LIFE · SWEAT',
          pages: [
            { image: 'assets/img-04.jpg', alt: 'KISS OF LIFE《SWEAT》日版 MV 雨中群舞，彩色印花吊带、牛仔热裤和系带及膝靴', source: 'https://youtu.be/dsGK0HZZx1k', title: '雨中群舞', caption: '彩色印花吊带、牛仔热裤和及膝长靴，在湿发与冷色雨幕里保留夏日热度。', tags: ['夏日辣妹', '雨中群舞'] },
            { image: 'assets/img-12.jpg', alt: 'KISS OF LIFE《SWEAT》概念照，四名成员穿彩色机车街头造型站在摩托车前', source: 'https://kpopping.com/kpics/kiss-of-life-3rd-single-sweat-concept-photos', title: '机车前群像', caption: '绿黄镂空连体衣、铆钉灰短裙、粉色抹胸配红短裙与链条腰带，把夏日造型推向机车街头。', tags: ['机车街头', '链条腰带'] },
            { image: 'assets/img-13.jpg', alt: 'KISS OF LIFE《SWEAT》沙滩派对概念照，四人穿波西米亚印花吊带与流苏裙', source: 'https://WWW.ALLKPOP.COM/article/2026/08/kiss-of-life-embrace-a-beach-party-concept-for-japanese-ep-sweat', title: '沙滩派对', caption: '波西米亚印花吊带、流苏裙与彩色凉鞋，四人造型从街头切换到热带庭院。', tags: ['沙滩派对', '波西米亚'] },
            { image: 'assets/img-14.jpg', alt: 'KISS OF LIFE《SWEAT》暗夜概念照，四人穿金属圆片抹胸、流苏短裤和链条绑带凉鞋', source: 'https://koreanindo.net/2026/07/21/kiss-of-life-bagikan-foto-konsep-pertama-untuk-sweat/', title: '暗夜波西米亚', caption: '金属圆片抹胸、流苏短裤与链条绑带凉鞋，利用反光细节拉出更浓的音乐节氛围。', tags: ['金属圆片', '流苏'] }
          ]
        },
        lesserafim: {
          artist: 'LE SSERAFIM · MADE MY NIGHT',
          pages: [
            { image: 'assets/img-05.jpg', alt: 'LE SSERAFIM《YOU JUST MADE MY NIGHT》MV 群舞，黑色短装和银色金属光泽连衣裙形成赛博造型', source: 'https://www.youtube.com/watch?v=Y1Lah0BM0KQ', title: '赛博夜色群舞', caption: '深色打底叠银色金属光泽，露脐轮廓、低腰下装和强姿态一起构成 cyber-pop。', tags: ['cyber-pop', '金属光泽'] },
            { image: 'assets/img-15.jpg', alt: 'LE SSERAFIM 成员 Kazuha 穿银色金属亮片迷你裙和白色及膝靴站在碎裂玻璃舱体前', source: 'https://thehashtag.co.kr/%eb%a5%b4%ec%84%b8%eb%9d%bc%ed%95%8c-%ec%b9%b4%ec%a6%88%ed%95%98-%ec%8b%b1%ea%b8%80-2%ec%a7%91-%eb%a9%94%ec%9d%b4%eb%93%9c-%eb%a7%88%ec%9d%b4-%eb%82%98%ec%9d%b4%ed%8a%b8-2%ec%b0%b8-%eb%b9%84%ec%a3%bc%ec%96%bc-%ec%bd%98/', title: 'Kazuha · 全身', caption: '银色金属亮片迷你裙叠透视长袖，白色及膝靴把碎裂玻璃舱体前的赛博轮廓完整拉长。', tags: ['CHEMICAL NIGHT', '全身造型'] },
            { image: 'assets/img-16.jpg', alt: 'LE SSERAFIM 五人在赛博都市大屏前穿奶白和米色系舞台服群舞', source: 'https://www.tenasia.co.kr/article/2026091437774', title: '奶白舞台群像', caption: '五人用奶白与米色系 performance 造型，在赛博都市大屏前形成比 MV 更柔和的一组层次。', tags: ['performance', '奶白色系'] },
            { image: 'assets/img-17.jpg', alt: 'LE SSERAFIM 夜景群舞，中央成员穿银色吊带裙，其余成员穿黑色露脐上衣与短裤或长裤', source: 'https://kstyle.com/article.ksn?articleNo=2283826', title: '黑银夜景群舞', caption: '中央银色吊带裙成为反光焦点，其余黑色露脐上衣配短裤或长裤，清楚拉开明暗对比。', tags: ['MV 夜景', '黑银对比'] }
          ]
        }
      };
      /* Expand the swipe library with every locally verified image. Do not duplicate an image to inflate a book. */
      magazineBooks.kiiikiii.pages.unshift({
        image: 'assets/img-18.jpg',
        alt: 'KiiiKiii《Pop Off Pop Off》概念照，一名成员穿蓝白条纹上衣与粉色下装，配尖钉帽和翅膀造型',
        source: 'https://theqoo.net/square/4305166902?%3Bdocument_srl=2747647606&%3Bpage=16&listStyle=viewer&m=1',
        title: '蓝粉派对局部',
        caption: '蓝白条纹、粉色下装、尖钉帽和翅膀配饰都很清楚；腿部被前景遮挡，所以这页明确标为局部素材。',
        tags: ['Y2K 派对', '局部素材']
      });
      magazineBooks.kiss.pages = magazineBooks.kiss.pages.slice(0, 3);
      magazineBooks.lesserafim.pages.push({
        image: 'assets/img-19.jpg',
        alt: 'LE SSERAFIM 成员 Sakura 穿银色未来感迷你裙和白色长靴的全身概念照',
        source: 'https://thehashtag.co.kr/%eb%a5%b4%ec%84%b8%eb%9d%bc%ed%95%8c-%ec%b9%b4%ec%a6%88%ed%95%98-%ec%8b%b1%ea%b8%80-2%ec%a7%91-%eb%a9%94%ec%9d%b4%eb%93%9c-%eb%a7%88%ec%9d%b4-%eb%82%98%ec%9d%b4%ed%8a%b8-2%ec%b0%b8-%eb%b9%84%ec%a3%bc%ec%96%bc-%ec%bd%98/',
        title: '银白赛博全身',
        caption: '银色未来感迷你裙、白色长靴与冷色背景形成完整的纵向轮廓，适合看整套比例。',
        tags: ['CHEMICAL NIGHT', '全身造型']
      });
      magazineBooks.niziu = {
        artist: 'NiziU · SOUR GRAPES',
        pages: [
          { image: 'assets/img-20.jpg', alt: 'NiziU《Sour Grapes》概念照，九名成员以街头风全身造型围坐绿色沙发', source: 'https://www.allkpop.com/upload/2026/09/content/121845/1789253128-image.png', title: '绿沙发九人群像', caption: 'NiziU《Sour Grapes》概念照 · 绿沙发街头风全身造型（9 人）', tags: ['首张韩国迷你专辑', '九人群像'] },
          { image: 'assets/img-21.jpg', alt: 'NiziU 成员 Rima 穿橙色拼色上衣、棕色短裙与黑色长靴的全身概念照', source: 'https://www.allkpop.com/upload/2026/09/content/121838/1789252739-image.png', title: 'Rima · 橙棕全身', caption: 'NiziU《Sour Grapes》概念照 · 橙色拼色上衣配棕裙黑靴（Rima）', tags: ['Rima', '全身造型'] },
          { image: 'assets/img-22.jpg', alt: 'NiziU 夜晚斑马线概念大合影，9 人以黑色系造型出镜，中央成员穿白色荷叶边长裙，俯视角度全身展示', source: 'https://0.soompi.io/wp-content/uploads/2026/09/09060826/NiziU_79dd32.jpg', title: '斑马线黑夜群像', caption: '夜晚斑马线概念大合影——9 人以黑色系造型出镜（皮衣、针织、蕾丝、皮裤等），中央成员一条白色荷叶边长裙点睛，俯视角度全身展示。', tags: ['黑色系', '九人群像'] }
        ]
      };
      magazineBooks.meovv = {
        artist: 'MEOVV · GO HARD',
        pages: [
          { image: 'assets/img-23.jpg', alt: 'MEOVV《GO HARD》预告近景，成员佩戴黑色网纱面纱与贝雷帽', source: 'https://www.youtube.com/watch?v=tGragtYHmz0', title: '网纱面纱近景', caption: '黑色网纱面纱与贝雷帽能看清暗黑校服概念；这一页是近景素材。', tags: ['preppy goth', '近景素材'] },
          { image: 'assets/img-24.jpg', alt: 'MEOVV 成员坐在楼梯上，穿黑色贝雷帽、西装外套、短裙、过膝薄袜与方扣玛丽珍鞋', source: 'https://www.allkpop.com/upload/2026/10/content/071209/1791389392-image.png', title: '楼梯校服全身', caption: '2026-10-08 校服概念照：黑色贝雷帽、西装外套与短裙，搭配黑色过膝薄袜和方扣玛丽珍鞋。', tags: ['暗黑校服', '全身造型'] },
          { image: 'assets/img-25.jpg', alt: 'MEOVV 成员立于楼梯扶手旁，穿黑色贝雷帽、西装、白衬衫、领带和蕾丝边褶皱短裙', source: 'https://www.allkpop.com/upload/2026/10/content/071210/1791389403-image.png', title: '扶手旁学院造型', caption: '同系列校服概念照：黑色贝雷帽与西装叠白衬衫、黑领带，褶皱短裙以蕾丝边收尾。', tags: ['preppy goth', '学院造型'] }
        ]
      };
      magazineBooks.nmixx = {
        artist: 'NMIXX · STRANGE MUSE',
        pages: [
          { image: 'assets/img-26.jpg', alt: 'NMIXX《Strange Muse》概念照，成员以黑色猫耳发型、薄纱上衣和银色戒指呈现暗黑造型', source: 'https://iimages4k.com/?pid=631981760246548330', title: '暗黑配饰近景', caption: '猫耳发型、黑色薄纱、银色戒指和长手套细节清楚，但不是全身照。', tags: ['暗黑浪漫', '近景素材'] },
          { image: 'assets/img-27.jpg', alt: 'NMIXX 六人位于混凝土楼梯，Kyujin 拉开水晶发光弓箭，成员穿黑裙、花裙、格纹裙与阔腿裤', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/e48f24b6-7450-4624-2fb3-dfe740a36b00/public', title: '水晶弓楼梯群像', caption: '官方 6th Mini-Album 概念照：Kyujin 拉开水晶发光弓箭，六人的黑裙、花裙、格纹裙与阔腿裤各自成套。', tags: ['官方概念照', '六人群像'] },
          { image: 'assets/img-28.jpg', alt: 'NMIXX 六人蹲坐在混凝土天桥上，穿与水晶弓概念照相同的一组造型', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/19aed1a6-a0b4-4f49-80e9-468c32cc7200/public', title: '天桥蹲姿群像', caption: '同一套官方概念造型换到天桥蹲姿构图，可以对照黑裙、花裙、格纹裙与阔腿裤的群体层次。', tags: ['官方概念照', '同套造型'] }
        ]
      };
      magazineBooks.illit = {
        artist: 'ILLIT · BREAK EVEN',
        pages: [
          { image: 'assets/img-29.jpg', alt: 'ILLIT《BREAK EVEN》概念片群体近景，四名成员以冷色调学院造型看向镜头', source: 'https://www.youtube.com/watch?v=JIbxXHEKuVA', title: '冷色学院群像', caption: '冷色调、格纹与制服轮廓建立 dark grunge × preppy 氛围；这一帧是群体近景。', tags: ['dark grunge', '群体近景'] },
          { image: 'assets/img-30.jpg', alt: 'ILLIT 的 Yunah、Minju、Wonhee、Iroha 穿紫色开衫、黄绿色衬衫裙与浅蓝外套，在便签白板前拿待办清单和小票道具', source: 'https://imagedelivery.net/l1Bzo8LRyoaogf5OFVsfnA/8e7f7516-3b59-4217-45d2-8c94227e5f00/public', title: 'Admin Night 彩色合影', caption: 'GLLIT 版 Admin Night 概念：紫色开衫、黄绿色衬衫裙和浅蓝外套，搭配待办清单、小票道具与便签白板。', tags: ['GLLIT 版', 'Admin Night'] }
        ]
      };
      magazineBooks.ive = {
        artist: 'IVE · LOOKS CAN KILL',
        pages: [
          { image: 'assets/img-31.jpg', alt: 'IVE 三位成员分别戴定制超级英雄面具并穿贴身戏服，置于橙色、黄色和蓝色背景的三联拼图中', source: 'https://www.allkpop.com/upload/2026/10/content/031847/1791067652-image.png', title: '超级英雄三联拼图', caption: '本回归期 superhero 概念：三位成员分别佩戴定制面具与贴身戏服，橙、黄、蓝纯色背景强化角色区分。', tags: ['superhero', '三联拼图'] },
          { image: 'assets/img-32.jpg', alt: 'IVE《Looks Can Kill》Girl Hero 概念照，六人粉色背景群像，各自穿招牌色超级英雄造型、戴面具与长手套', source: 'https://www.allkpop.com/article/2026/10/ive-unveils-vibrant-girl-hero-concept-photos-for-upcoming-looks-can-kill-ep', title: 'Girl Hero 粉幕群像', caption: '《Looks Can Kill》EP Girl Hero 概念照：六人招牌色超级英雄造型，面具与长手套统一队伍识别，粉色背景六人群像。来源：allkpop 报道。', tags: ['Girl Hero', '六人群像'] },
          { image: 'assets/img-33.jpg', alt: 'IVE《Looks Can Kill》Girl Hero 概念照，六人白色背景不同站位，成员手持面具，穿招牌色超级英雄造型与长手套', source: 'https://www.allkpop.com/article/2026/10/ive-unveils-vibrant-girl-hero-concept-photos-for-upcoming-looks-can-kill-ep', title: 'Girl Hero 白幕合影', caption: '《Looks Can Kill》EP Girl Hero 概念照：白色背景不同站位，成员手持面具，招牌色造型与长手套延续超级英雄设定。来源：allkpop 报道。', tags: ['Girl Hero', '手持面具'] },
          { image: 'assets/img-34.jpg', alt: 'IVE 成员 Liz 的《Looks Can Kill》Hero Comics 造型多格拼贴：黑色短款上衣配宝蓝腰带、黑色阔腿裤与宝蓝腕带，手持叉子道具，背景为靶心与训练场', source: 'https://www.allkpop.com/upload/2026/10/content/150132/1792042379-1.jpg', title: 'Liz · Hero Comics 拼贴', caption: 'Liz — 《Looks Can Kill》“Hero Comics”造型多格拼贴：黑色短款上衣配宝蓝腰带、黑色阔腿裤、宝蓝腕带，叉子道具与靶心背景，英雄学院训练主题（2026-10-14 Starship 公开的 Hero Comics 系列）。', note: '注：这张图本身就是一张多格拼贴——同一套造型、多个画面拼成一格，不是单张照片；因此只作为一页完整收录，不拆开裁成多页。', tags: ['Hero Comics', 'Liz', '多格拼贴'] }
        ]
      };
      magazineBooks.soyeon = {
        artist: 'SOYEON · TOESA',
        pages: [
          { image: 'assets/img-35.jpg', alt: 'SOYEON《I am gonna TOESA》办公室概念图，人物背对镜头举起双臂，粉白绶带与办公桌可见', source: 'https://www.mnetplus.world/media/en/videos/6aa28ca295e7cd129e6eaf10', title: '办公室辞职概念', caption: '粉白绶带、工位和举臂姿态把“办公室辞职”叙事放进画面；目前不是完整正面全身照。', tags: ['办公室叛逆', '概念局部'] },
          { image: 'assets/img-36.jpg', alt: 'SOYEON《I’m gonna TOESA》办公室概念照，穿白裙与粉色绶带站在办公区', source: 'https://www.allkpop.com/upload/2026/09/content/031123/1788449039-image.png', title: '白裙办公室造型', caption: 'SOYEON《I’m gonna TOESA》概念照 · 白裙配粉色绶带办公室造型', tags: ['办公室叛逆', '白裙造型'] },
          { image: 'assets/img-37.jpg', alt: 'SOYEON《I’m gonna TOESA》竖构图概念照，完整呈现粉白办公室主题全身造型', source: 'https://www.allkpop.com/upload/2026/09/content/031123/1788449035-image.png', title: '竖构图全身', caption: 'SOYEON《I’m gonna TOESA》概念照 · 竖构图全身造型', tags: ['What a Wonderful Life', '全身造型'] },
          { image: 'assets/img-38.jpg', alt: 'SOYEON TOESA 回归期专访写真，白色长袖连衣裙配黑色波浪滚边、发带与宽手镯、长靴，绿色灯笼光影背景', source: 'https://www.allkpop.com/upload/2026/09/content/070404/1788768249-soyeon-interview-soyeon-green-lanterns.jpg', title: '绿灯笼专访写真', caption: 'TOESA 回归期专访写真——白色长袖连衣裙配黑色波浪滚边、发带与宽手镯、长靴，绿色灯笼光影背景。', tags: ['专访写真', '白色连衣裙'] },
          { image: 'assets/img-39.jpg', alt: 'SOYEON 2026 年 9 月 TOESA 宣传期舞台造型，浅蓝色短款拉链背心配深蓝色低腰泼墨阔腿牛仔裤与黑色宽腰带，全身完整', source: 'https://withnews.co.kr/wp-content/uploads/2026/09/coach-disena-un-look-exclusivo-para-soyeon-de-gi-dle-en-su-g-es.webp', title: '浅蓝背心舞台全身', caption: '2026 年 9 月 TOESA 宣传期舞台造型——浅蓝色短款拉链背心配深蓝色低腰泼墨阔腿牛仔裤、黑色宽腰带，全身造型完整。', tags: ['舞台造型', '阔腿牛仔裤'] }
        ]
      };
      /* 打歌舞台追加页（2026-10-25）：每本在原有页面后追加，图片均已预检（可打开、为图片、全身舞台造型与所述 era 相符）。 */
      magazineBooks.ive.pages.push({
        image: 'assets/img-40.jpg',
        alt: 'IVE《Looks Can Kill》Show! Music Core 2026-10-24 舞台，六名成员穿黑与深灰长袖上衣、迷你裙与过膝靴的全身造型',
        source: 'https://www.youtube.com/watch?v=gqSZzFjPl2U',
        title: 'Music Core · 黑灰 Hero 全身',
        caption: 'Show! Music Core 打歌舞台（2026-10-24）——黑/深灰 hero 风：长袖上衣 + 迷你裙 + 过膝靴，六人造型全身可见。本页图片为 MBCkpop FullCam 缩略图，左下角有文字、底部边缘有观众剪影，但服装全身可见。',
        tags: ['打歌舞台', 'Music Core', '全身造型']
      });
      magazineBooks.nmixx.pages.push({
        image: 'assets/img-41.jpg',
        alt: 'NMIXX《Birthday Wish》M Countdown 2026-10-22 初舞台，成员穿宽松破洞牛仔裤与印花短上衣的全身造型',
        source: 'https://pbs.twimg.com/media/HQOVmuiboAA3-Fg?format=jpg&name=orig',
        title: 'M Countdown · 破洞牛仔全身',
        caption: 'M Countdown（M2 fancam still）· 2026-10-22 初舞台——宽松破洞牛仔裤 + 印花短上衣，黄蓝配色与涂鸦舞台背景，全身造型完整。',
        tags: ['打歌舞台', 'M Countdown', '全身造型']
      });
      magazineBooks.meovv.pages.push({
        image: 'assets/img-42.jpg',
        alt: 'MEOVV《GO HARD》Show! Music Core 2026-10-17 舞台，五名成员穿亮片短裤、骑行夹克与长靴的全身造型',
        source: 'https://www.youtube.com/watch?v=dDp7gAbgFpc',
        title: 'Music Core 10/17 · 亮片骑行全身',
        caption: 'Show! Music Core 打歌舞台（2026-10-17）——亮片短裤 + 骑行夹克 + 靴子，五人全身造型完整。（MBCkpop FullCam 缩略图，左下角有节目文字）',
        tags: ['打歌舞台', 'Music Core', '全身造型']
      });
      magazineBooks.meovv.pages.push({
        image: 'assets/img-43.jpg',
        alt: 'MEOVV《GO HARD》Show! Music Core 2026-10-24 舞台，五名成员穿红黑赛车皮裤与黑色短上衣的全身造型',
        source: 'https://www.youtube.com/watch?v=xnxW8vUgpSE',
        title: 'Music Core 10/24 · 红黑赛车全身',
        caption: 'Show! Music Core 打歌舞台（2026-10-24）——红黑赛车皮裤 + 黑色短上衣，红幕舞台前五人全身造型完整。（MBCkpop FullCam 缩略图，左下角有节目文字）',
        tags: ['打歌舞台', 'Music Core', '全身造型']
      });
      magazineBooks.niziu.pages.push({
        image: 'assets/img-44.jpg',
        alt: 'NiziU《Sour Grapes》Show Champion 2026-10-07 舞台，成员穿白衬衫、藏青皮马甲与百褶迷你裙',
        source: 'https://cdn.livedoor.jp/kstyle/9c97dec61795befb60d51c6df5663858.jpg/r.580x0',
        title: 'Show Champion · 皮马甲百褶裙',
        caption: 'Show Champion 打歌舞台（2026-10-07）——白衬衫 + 藏青皮马甲 + 百褶迷你裙，学院感造型成套可见。',
        note: '注：画面下缘裁到靴口上方，鞋履未入镜；白衬衫、皮马甲与百褶裙完整可见。',
        tags: ['打歌舞台', 'Show Champion']
      });
      magazineBooks.lesserafim.pages.push({
        image: 'assets/img-45.jpg',
        alt: 'LE SSERAFIM《Made My Night》Inkigayo 2026-09-20 舞台，五名成员穿粉彩短上衣与白色迷你裙的全身造型',
        source: 'https://oppastore.com/cdn/shop/articles/HSq_RT8awAE1G2R_e2ceaeee-b30d-4428-a7e4-51e3914f3303.jpg?crop=center&height=788&v=1789921589&width=1400',
        title: 'Inkigayo · 粉彩白裙全身',
        caption: 'Inkigayo 打歌舞台（2026-09-20）——粉彩短上衣 + 白色迷你裙，霓虹都市舞台上五人全身造型完整。',
        tags: ['打歌舞台', 'Inkigayo', '全身造型']
      });
      /* KiiiKiii 打歌舞台追加页（2026-10-25）：在原有 2 页后追加，图片均已预检（可打开、为图片、全身舞台造型与所述场次相符）。 */
      magazineBooks.kiiikiii.pages.push({
        image: 'assets/img-46.jpg',
        alt: 'KiiiKiii《Pop Off Pop Off》Inkigayo 2026-08-23 舞台，五名成员穿条纹、紫色、海军蓝与粉色 Y2K polo 连衣裙的全身造型',
        source: 'https://www.youtube.com/watch?v=phQXJ6LAFSA',
        title: 'Inkigayo 8/23 · Polo 连衣裙全身',
        caption: 'SBS Inkigayo FullCam（2026-08-23）——Y2K polo 连衣裙造型：条纹、紫色、海军蓝与粉色 polo 连衣裙配彩色绑带与厚底运动鞋，五人全身造型完整。（SBS Kpop FullCam 缩略图，左下角有节目文字）',
        tags: ['打歌舞台', 'Inkigayo', '全身造型']
      });
      magazineBooks.kiiikiii.pages.push({
        image: 'assets/img-47.jpg',
        alt: 'KiiiKiii《Pop Off Pop Off》M Countdown 2026-08-27 舞台，五名成员穿印花 T 恤、短款上衣与迷你裙的全身造型',
        source: 'https://www.youtube.com/watch?v=VgtQXXpoSxk',
        title: 'M Countdown 8/27 · 印花 T 恤全身',
        caption: 'M Countdown（M2 fancam）（2026-08-27）——印花 T 恤造型：字母印花 T 恤与短款上衣配迷你裙、短裤，右侧成员为紫色荷叶边迷你连衣裙，五人全身造型完整。（M2 MPD 直拍缩略图，左下角有节目文字）',
        tags: ['打歌舞台', 'M Countdown', '全身造型']
      });
      magazineBooks.kiiikiii.pages.push({
        image: 'assets/img-48.jpg',
        alt: 'KiiiKiii《Pop Off Pop Off》Inkigayo 2026-08-30 舞台，五名成员穿低腰喇叭牛仔裤与 Y2K 上衣的全身造型',
        source: 'https://www.youtube.com/watch?v=ksw_m5-TrBg',
        title: 'Inkigayo 8/30 · 牛仔套装全身',
        caption: 'SBS Inkigayo FullCam（2026-08-30）——Y2K 牛仔套装造型：低腰喇叭牛仔裤配粉色露肩上衣、浅蓝背心、银色挂脖上衣、豹纹与金色上衣，五人全身造型完整。（SBS Kpop FullCam 缩略图，左下角有节目文字）',
        tags: ['打歌舞台', 'Inkigayo', '全身造型']
      });
      /* 「找类似款」搜索词：按每页照片提炼的核心单品/风格（英文），由图片文件名索引。
         Lewkin 用较具体的词组；Musinsa 搜索对长词组几乎无结果，只用 1 个核心单品词
         （最多 2 个词，仅限 mary janes / cargo pants 这类固定词组）。 */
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
      /* Musinsa 专用短词：每页只保留 1 个最核心的单品词，去掉颜色/材质/风格修饰与多单品组合。 */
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
          event.currentTarget.textContent = type === 'tour' ? (states[type].desc ? '日期：远 → 近' : '日期：近 → 远') : (states[type].desc ? '日期：新 → 旧' : '日期：旧 → 新');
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

      /* 舞台回顾：一个搜索框同时过滤两个回顾板块（按歌手 / 歌名匹配行内全部文字）。 */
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
        stageCount.textContent = visible + ' 场';
      }
      stageSearch.addEventListener('input', filterStages);
    }());
  