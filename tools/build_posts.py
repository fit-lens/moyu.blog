# -*- coding: utf-8 -*-
"""Build the static article pages for 墨屿 MOYU.

Run:  python tools/build_posts.py
The generated HTML is intentionally dependency-free and lives in posts/.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"

POSTS = [
    {
        "slug": "code-mountain",
        "title": "在终端里种一座山",
        "category": "随笔",
        "category_en": "ESSAY",
        "tags": ["生活", "自然", "命令行"],
        "date": "2026-11-28",
        "date_display": "2026.11.28",
        "read": 5,
        "char": "山",
        "excerpt": "把一天里最安静的四十分钟交给命令行。屏幕是黑的，字是绿的，心里却慢慢长出一片山色。",
        "lede": "关于注意力、命令行，以及一个写代码的人如何在屏幕里给自己留一座山。",
        "body": r"""
<p>晚上十一点十七分，我关掉客厅的顶灯，只留一盏落在键盘边的台灯。屏幕暗下来，终端里那行绿色的提示符像一小片夜光。</p>
<p>白天，我的浏览器开着二十几个标签页：需求文档、设计稿、监控面板、没写完的邮件。它们一起发光，一起催促，像一座过于拥挤的城市。到了夜里，我会把这一切关掉，只打开一个空白终端。光标闪一下，再闪一下，世界就安静了。</p>
<p>朋友说，你这是在逃避。我想了想，也许吧。但更多时候，我觉得自己是在种一座山。</p>

<h2 id="silence">一、把一天调成静音</h2>
<p>写代码的人很容易把「快」当成唯一的美德：更快的构建、更快的反馈、更快的上线。我们优化一切，却很少优化自己坐下来时的那口气。</p>
<p>有一次连续加班两周，项目终于发版。我回到家，发现自己连电影都看不进去，只想把手机扣在桌上。那天晚上我没有开电脑，而是拿了一张纸，把第二天真正重要的三件事写下来。第二天，我用了四十分钟把它们做完，剩下的时间都在处理那些「看起来很重要」的噪音。</p>
<blockquote><p>命令行最迷人的地方，不是效率，而是它把世界缩小成一行。你只能输入一件事，然后等它发生。</p></blockquote>
<p>这种「一次只做一件事」的限制，反而让人松一口气。</p>

<h2 id="garden">二、命令行是一座小园林</h2>
<p>我常用一个不太准确的比喻：命令行像一座小园林。它没有瀑布，也没有假山，只有一些很朴素的路径。</p>
<ul>
  <li><code>cd</code> 是推开一扇门。你从一个房间走到另一个房间，知道自己在哪里。</li>
  <li><code>ls</code> 是抬头看一眼。那里有什么，没有什么，一目了然。</li>
  <li><code>grep</code> 是沿着一条小径找石头上的字。你给出一个词，它把藏着这个词的地方指给你。</li>
  <li><code>git log</code> 是翻旧账，也是看年轮。每一行提交，都是某一天你在这里待过的证据。</li>
</ul>
<p>园林的好，不在于它大，而在于它知道哪里该停。终端也是这样：没有推荐流，没有红点，没有「你可能还喜欢」。它只回答你问的问题，然后继续沉默。</p>

<h2 id="path">三、给注意力修一条小径</h2>
<p>后来我给自己写了一个很小的脚本，放在 shell 的启动文件里。每次打开终端，它只做一件事：告诉我今天最重要的三件事，然后闭嘴。</p>
<pre><code># 只留下今天真正要做的三件事
today() {
  printf '%s\n' \
    "1. 写完那篇文章" \
    "2. 回一封重要的信" \
    "3. 去楼下走二十分钟"
}

# 打开终端时，轻轻提醒一次
today</code></pre>
<p>它不追踪完成率，不生成周报，也不给我发勋章。很多时候我一件都没做完，但它至少让我知道，自己原本想去哪里。</p>
<p>注意力不是一根可以无限拉长的橡皮筋。它更像一条小径，需要被修整、被扫干净，也需要在尽头留一个可以坐下来发呆的地方。</p>
<hr>
<p>现在，每到夜里，我还是会打开那个终端。屏幕是黑的，字是绿的。窗外没有山，但我知道，只要光标还在闪，我就还有一块地方，可以慢慢地、不被打扰地，种一点东西。</p>
""",
    },
    {
        "slug": "whitespace",
        "title": "留白不是空：界面里的呼吸感",
        "category": "设计",
        "category_en": "DESIGN",
        "tags": ["视觉", "排版", "设计原则"],
        "date": "2026-11-16",
        "date_display": "2026.11.16",
        "read": 5,
        "char": "白",
        "excerpt": "我们总想填满每一寸像素，却忘了空白本身也在说话。关于间距、节奏与视觉的沉默。",
        "lede": "留白不是没东西可放，而是一种主动的克制。它是界面里最便宜、也最容易被浪费的材料。",
        "body": r"""
<p>刚做设计的时候，我有个坏习惯：每做完一屏，总觉得哪里还空着，于是再塞一个卡片、一条提示、一个「了解更多」。好像只有把所有像素填满，才算对得起这块屏幕。</p>
<p>直到有一次，一位前辈把我的稿子投到墙上，退后三步，说：「你看，它在喊。」</p>
<p>那天我第一次意识到，界面也会让人喘不过气。</p>

<h2 id="hunger">一、像素的饥饿</h2>
<p>我们对「空」的恐惧，往往来自不安全感。怕用户不知道下一步，怕信息不够完整，怕老板觉得这版「没做什么」。于是每个区域都被赋予使命，每个角落都要产生点击。</p>
<p>但用户的注意力不是无限的自助餐。每多一个元素，就多一次判断；每多一次判断，就多一分疲惫。真正让人留下来的界面，通常不是给得最多的那个，而是最知道什么时候停的那个。</p>
<blockquote><p>留白不是「没有设计」，而是「设计到刚好」。</p></blockquote>

<h2 id="relationship">二、留白是关系，不是空白</h2>
<p>很多人把留白理解成「把东西拉开一点」。这只说对了一半。留白真正的作用，是建立关系。</p>
<p>两个标题挨得近，它们就被读成一组；一段正文离上一段太远，读者会以为话题已经结束。间距不是装饰，它是无声的语法。它告诉眼睛：什么属于什么，哪里该停，哪里该继续。</p>
<p>所以我更愿意把留白叫作「呼吸」：吸，是把相关的东西收在一起；呼，是给下一组内容让出空间。一吸一呼之间，页面才有了节奏。</p>

<h2 id="rhythm">三、三种呼吸</h2>
<p>如果一定要给初学者一个起点，我会从三种尺度的呼吸开始。</p>
<ul>
  <li><strong>组件内：</strong>文字与边框之间的距离。它决定一个按钮是局促还是从容。通常先确定一个 4 或 8 的基数，再让所有内边距成为它的倍数。</li>
  <li><strong>组件间：</strong>卡片与卡片、字段与字段之间的距离。它决定信息的密度。相邻关系越强，间距越小；关系越弱，间距越大。</li>
  <li><strong>区块间：</strong>章节与章节之间的距离。它是页面的「换气口」，也是阅读节奏的分段符。宁可大一点，也不要让两个不相关的区块挤在一起。</li>
</ul>
<p>三种呼吸不需要一样大，但需要说同一种语言。最怕的是：按钮里 7px，卡片间 13px，章节间 21px。每个数字都像随手写的，页面就会显得不安。</p>

<h2 id="silence">四、让界面学会沉默</h2>
<p>留白做到最后，其实是在做减法：删掉不必要的说明，删掉重复的入口，删掉那些「以防万一」的提示。不是信息不重要，而是你要相信用户，也相信内容本身。</p>
<p>当然，克制不等于空洞。一张海报可以只有一行字，但那一行字必须站得住。留白把舞台让出来，前提是台上的人值得被看见。</p>
<hr>
<p>现在每做完一屏，我会把稿子缩到 30%，眯起眼睛看。如果第一眼看到的是密密麻麻的方块，而不是清晰的主次，我就知道：该删了。</p>
<p>好的界面，应该像一间打扫过的房间。东西不多，但每一样都在它该在的地方。</p>
""",
    },
    {
        "slug": "css-themes",
        "title": "用 CSS 变量驯服三套视觉语言",
        "category": "技术",
        "category_en": "TECH",
        "tags": ["前端", "CSS", "设计系统"],
        "date": "2026-10-30",
        "date_display": "2026.10.30",
        "read": 6,
        "char": "变",
        "excerpt": "同一份 DOM，如何在科技、古风与极简之间自由切换？一次关于设计令牌与语义化变量的实践。",
        "lede": "不是写三份 CSS，而是让同一套组件学会三种说话方式。",
        "body": r"""
<p>这个博客有三种皮肤：科技、古风、简约。它们看起来像三个完全不同的网站：一个冷光、一个宣纸、一个近乎无色。但它们的 HTML 是同一份，组件也是同一套。</p>
<p>做法并不神秘：把「长什么样」从组件里抽出来，变成一组有语义的变量，再让主题只负责换值。</p>

<h2 id="tokens">一、先有词汇，再有皮肤</h2>
<p>最早我犯过一个错误：给每个主题写一套覆盖样式。</p>
<pre><code>html[data-theme="ink"] .card { background: #f8f2e6; }
html[data-theme="ink"] .card h3 { color: #29231c; }
html[data-theme="ink"] .card p { color: #6d6152; }
/* ……然后是 tech、pure，以及每个组件 */</code></pre>
<p>三天后，我有了三百行互相打架的选择器。每加一个组件，就要在三个地方各写一遍。主题不是皮肤，而是一场无休止的补丁。</p>
<p>后来我把变量分成两层。第一层是基础令牌：颜色、字体、圆角、阴影、间距，它们只描述「有什么」。第二层是语义令牌：背景、表面、正文、次要文字、强调色、分隔线，它们描述「用在哪里」。</p>
<pre><code>:root {
  --bg: #f7f6f3;
  --surface: #ffffff;
  --text: #161616;
  --muted: #6f6d68;
  --accent: #171717;
  --line: #dedbd3;
  --radius-card: 0px;
}</code></pre>
<p>组件只认第二层，永远不直接写十六进制颜色。</p>

<h2 id="semantic">二、语义层是中间人</h2>
<p>主题切换时，只改语义令牌的值。科技主题把背景压到近黑，把强调色换成青绿；古风主题换成宣纸与朱砂；简约主题则几乎抽掉所有颜色，只留下墨色与留白。</p>
<pre><code>html[data-theme="ink"] {
  --bg: #f1eadb;
  --surface: #f8f2e6;
  --text: #29231c;
  --muted: #6d6152;
  --accent: #9f2f27;
  --line: rgba(68, 52, 34, .17);
  --radius-card: 2px;
}

html[data-theme="tech"] {
  --bg: #05070d;
  --surface: #0b1220;
  --text: #e9f1ff;
  --muted: #93a3ba;
  --accent: #5eead4;
  --line: rgba(143, 171, 209, .17);
  --radius-card: 18px;
}</code></pre>
<p>注意，切换的不只是颜色。圆角、字体、阴影、甚至动效的缓动曲线，都可以是主题的一部分。古风的卡片几乎不圆角，阴影很轻；科技的卡片圆角更大，带一点冷光。这样切换时，变化的是气质，而不只是色相。</p>

<h2 id="skin">三、组件只认语义</h2>
<p>于是组件可以写得非常干净：</p>
<pre><code>.card {
  background: var(--surface);
  color: var(--text);
  border: 1px solid var(--line);
  border-radius: var(--radius-card);
  box-shadow: var(--card-shadow);
}

.card p {
  color: var(--muted);
}</code></pre>
<p>组件不需要知道当前是哪套主题。它只说：「我是一个表面，我有一段正文，我有一条分隔线。」主题负责回答这些词在当前语境里长什么样。</p>
<p>这也是设计令牌真正有价值的地方：它让「改版」从一次全局搜索替换，变成一次有边界的值修改。</p>

<h2 id="details">四、三种气质，藏在细节里</h2>
<p>颜色最容易做，也最容易被误认为全部。真正让三套主题站住的，是一些更细的决定。</p>
<ul>
  <li><strong>字体：</strong>科技风用无衬线、紧字距，标题有重量；古风用楷体与宋体，字号更大、字距更松；简约风用宋体做大标题，正文保持无衬线，形成克制的对比。</li>
  <li><strong>圆角：</strong>科技 18px，古风 2px，简约 0。圆角越小，越像纸与印刷；越大，越像屏幕与界面。</li>
  <li><strong>阴影：</strong>科技用黑色大扩散，制造悬浮感；古风用暖褐色的极浅阴影，像纸落在桌上；简约几乎不用阴影，只靠线和留白。</li>
  <li><strong>动效：</strong>科技可以快、可以有光；古风要慢、要像墨晕开；简约最好几乎察觉不到。</li>
</ul>
<aside class="note">
  <span class="note-title">NOTE / 一个容易忽略的坑</span>
  <p>变量名不要带主题色彩，比如 <code>--blue</code>、<code>--paper</code>。主题一换，词就不准了。用 <code>--accent</code>、<code>--surface</code> 这样的语义名，组件才能真的与皮肤解耦。</p>
</aside>
<p>最后，切换主题时记得处理首屏闪烁：在 <code>&lt;head&gt;</code> 里用一段很小的内联脚本读取 <code>localStorage</code>，在 CSS 加载前就把 <code>data-theme</code> 写到 <code>&lt;html&gt;</code> 上。否则用户会先看到默认主题，再闪一下变成他选的那套。</p>
<hr>
<p>三套皮肤做完，我最大的收获不是 CSS 技巧，而是一个更普遍的原则：把「是什么」和「看起来怎样」分开。前者稳定，后者可以随语境流动。组件如此，写作如此，生活大概也是如此。</p>
""",
    },
    {
        "slug": "delete-code",
        "title": "深夜重构：关于删代码的勇气",
        "category": "技术",
        "category_en": "TECH",
        "tags": ["工程", "重构", "技术债"],
        "date": "2026-10-12",
        "date_display": "2026.10.12",
        "read": 5,
        "char": "删",
        "excerpt": "真正困难的不是写出来，而是承认有些东西不该存在。一次删掉 1200 行代码的复盘。",
        "lede": "删除不是否定过去，而是给未来腾出位置。",
        "body": r"""
<p>那天凌晨一点半，我按下删除键，屏幕上少了一千二百零四行代码。构建通过了，测试全绿，包体积小了 18KB。我盯着终端看了很久，没有想象中的心疼，反而像搬走了一件在客厅里放了三年、但从来没人坐的家具。</p>

<h2 id="not-wrong">一、那段代码没有错</h2>
<p>它曾经是对的。</p>
<p>两年前，产品要做一个「可配置的工作流」。我们设计了一套很灵活的抽象：节点、连线、条件、执行器。每个概念都有接口，每个接口都有实现。它确实能跑，也支撑过几个真实的客户。</p>
<p>后来需求变了。工作流被收敛成三条固定路径，配置入口下线，只剩下后台一个没人打开的旧页面。那套抽象还在，像一座只通往后院的桥。新同事不敢动它，老同事绕着它走。每次改相关逻辑，都要先读半小时代码，确认自己不会踩到某根看不见的线。</p>
<blockquote><p>代码不会因为「还能跑」就有存在的理由。它需要的是「还在被需要」。</p></blockquote>

<h2 id="questions">二、删之前，先问三个问题</h2>
<p>删除冲动谁都有，但勇气不等于鲁莽。我给自己定了三个问题，全部通过才动手。</p>
<ul>
  <li><strong>它解决了谁的问题？</strong>如果找不到一个具体的、仍然存在的使用者，那它大概率只是历史的化石。</li>
  <li><strong>删掉之后，最坏会发生什么？</strong>想清楚回滚成本。如果只是恢复一次提交，那就没什么可怕；如果会丢数据、断服务，就必须先做迁移和灰度。</li>
  <li><strong>如果明天要加回来，成本是多少？</strong>有时候「删掉」比「留着」更贵，因为业务可能只是暂时休眠。那就先标记弃用，而不是立刻处决。</li>
</ul>
<p>那套工作流抽象，三个问题的答案分别是：没人用了；最坏是回滚一次；加回来大约两天。于是它通过了。</p>

<h2 id="design">三、删除也是一种设计</h2>
<p>我们习惯把「设计」理解成增加：加一个功能，加一层抽象，加一个开关。但真正成熟的设计，往往体现在删减上。</p>
<p>删掉重复的组件，界面才有统一的语言；删掉过度的抽象，代码才有清晰的边界；删掉「以防万一」的配置，系统才有可预测的行为。每一次删除，都是在回答同一个问题：什么才是真正重要的？</p>
<p>当然，删除需要安全网。那次重构之前，我先做了三件事：补上覆盖核心路径的测试，确认没有外部系统依赖旧接口，把旧代码完整留在版本历史里。然后才拆掉桥。</p>
<aside class="note">
  <span class="note-title">NOTE / 一个可操作的习惯</span>
  <p>每次准备删大块代码前，先写一段「删除说明」：它曾负责什么、为什么不再需要、如何回滚。把它放进 PR 描述里。半年后，你会感谢当时那个把来龙去脉写清楚的自己。</p>
</aside>

<h2 id="left">四、留下来的东西</h2>
<p>删完之后，那个模块从 1900 行变成 700 行。新同事第一次读它，用了二十分钟，而不是半天。后来我们在这 700 行上加了两个新功能，都比预期快。</p>
<p>我慢慢明白，代码库不是一间仓库，而是一座花园。仓库追求「都有」，花园追求「都活」。有些植物需要修剪，有些需要移走，还有一些，得承认它本来就不适合种在这里。</p>
<hr>
<p>现在每次看到一段「能跑但没人爱」的代码，我都会想起那个凌晨。删除键并不冷酷，它只是替未来问了一句：这里，还值得留一盏灯吗？</p>
""",
    },
    {
        "slug": "garden-design",
        "title": "从《园冶》看信息架构",
        "category": "设计",
        "category_en": "DESIGN",
        "tags": ["古风", "信息架构", "空间"],
        "date": "2026-09-24",
        "date_display": "2026.09.24",
        "read": 5,
        "char": "园",
        "excerpt": "借景、障景、框景与游线——四百年前的造园术，意外地适合用来思考数字产品。",
        "lede": "《园冶》讲的是如何在有限的地里，安排山、水、亭、径。信息架构讲的是如何在有限的屏幕里，安排内容、路径与注意力。两者都在处理同一件事：人如何在空间里行走。",
        "body": r"""
<p>《园冶》是中国古代第一本系统的造园专著，作者计成，成书于 1631 年。书里有一句很有名的话：</p>
<blockquote><p>虽由人作，宛自天开。</p></blockquote>
<p>意思是，园林虽然是人造的，却要像天然生成的一样。第一次读到时，我想到的不是假山和池塘，而是那些让人用起来「不费劲」的界面。好的信息架构，也有这种「宛自天开」的感觉：你不需要学习它，只需要走进去。</p>

<h2 id="survey">一、相地：先看人从哪里来</h2>
<p>《园冶》开篇讲「相地」，也就是看地形、看朝向、看水源，再决定园子怎么布。做产品也一样。不是先画导航，而是先看用户从哪来、带着什么问题、此刻愿意花多少注意力。</p>
<p>一个从搜索结果进来的用户，和一个每天打开工作台的老用户，需要的入口完全不同。前者要的是一条最短的路，后者要的是一张熟悉的地图。把两者塞进同一个首页，往往两边都照顾不好。</p>

<h2 id="borrow">二、借景：把外面的东西请进来</h2>
<p>江南园林常把远处的塔、山、树「借」进园中，让有限的院墙里多出一层景深。数字产品里的「借景」，可以是嵌入的外部内容、开放的 API、与另一个产品的连接。</p>
<p>但借景有个前提：借来的东西必须成为园子的一部分，而不是贴上去的广告。一个生硬嵌入的第三方模块，就像在假山旁边立了一块广告牌，破坏了整体的气韵。判断标准很简单：它是否让用户更顺畅地完成原本要做的事？</p>

<h2 id="hide">三、障景：不要一次说完</h2>
<p>园林里常用假山、照壁挡住视线，让你绕过之后才看见主景。这种「先藏后露」叫障景。它不是故弄玄虚，而是控制节奏。</p>
<p>界面里的障景，就是渐进披露：先给结论，再给细节；先给三步，再给全部设置。把复杂藏起来，不是欺骗，而是尊重用户此刻的注意力。当然，藏起来的东西必须找得到。好的障景让人惊喜，坏的障景让人迷路。</p>

<h2 id="frame">四、框景：让重要的东西被看见</h2>
<p>一扇月洞门、一个漏窗，都是「框」。框的作用不是限制，而是聚焦。它把杂乱的背景挡掉，只留下一幅完整的画。</p>
<p>卡片、弹窗、视口、分区，都是界面里的框。一个设计得好的卡片，会在有限的面积里给出一个完整的小世界：标题、摘要、状态、下一步。用户不需要读完整个页面，也能判断要不要进入。</p>

<h2 id="route">五、游线：路要让人愿意走</h2>
<p>园林的妙处，在于路径从不直白。你绕过回廊，穿过月门，突然看见一池水。信息架构也需要游线：从首页到列表，从列表到详情，从详情到下一步动作。路径可以有迂回，但不能有断头。</p>
<p>我常用一个笨办法检查游线：闭上眼睛，想象自己是一个第一次来的用户，从打开页面开始，一步一步说出「我现在在哪、我为什么在这里、下一步能去哪」。如果说到第三步就卡住，说明路还没修好。</p>
<hr>
<p>《园冶》里还有一句话：「巧于因借，精在体宜。」大意是，巧妙在于借势，精致在于得体。做界面的人，大概也需要这两种能力：知道从哪里借力，也知道什么程度刚刚好。</p>
<p>四百年前的造园师没有见过屏幕，但他们理解人如何在空间里感到自在。这件事，一直没有变。</p>
""",
    },
    {
        "slug": "reading-2026",
        "title": "我的 2026 阅读与工具清单",
        "category": "随笔",
        "category_en": "ESSAY",
        "tags": ["阅读", "工具", "生活"],
        "date": "2026-09-08",
        "date_display": "2026.09.08",
        "read": 4,
        "char": "读",
        "excerpt": "一些在深夜陪我工作、写作和发呆的书与软件。没有生产力焦虑，只有真实的使用痕迹。",
        "lede": "不追求读得多，也不追求工具全。只留下那些真的被用过、且愿意再用一次的东西。",
        "body": r"""
<p>每年这个时候，我都会整理一次书桌和硬盘。今年没有做「年度总结」的宏大计划，只是想诚实记录一下：过去一年，哪些书和工具真的进入了我的日常。</p>

<h2 id="books">一、重读的几本书</h2>
<ul>
  <li><strong>《园冶》· 计成</strong>——今年读得最慢的一本。它讲造园，却总让我想到界面与信息架构。读的时候不必懂园林，懂「人怎么走路」就够了。</li>
  <li><strong>《设计中的设计》· 原研哉</strong>——重读。以前只看图，现在更在意那些几乎看不见的部分：空白、触感、以及「不设计」的设计。</li>
  <li><strong>《禅与摩托车维修艺术》· 罗伯特·波西格</strong>——一本关于「把事情做好」的书。它让我重新接受一件事实：认真修一把螺丝刀，和认真写一个函数，并没有高下之分。</li>
  <li><strong>《献给阿尔吉侬的花束》· 丹尼尔·凯斯</strong>——今年唯一读到眼眶发热的小说。聪明并不自动带来幸福，这个道理，写代码的人尤其容易忘。</li>
</ul>
<p>我不再给自己定「一年五十本」的目标。读得少一点，但每本都留一点时间反刍，反而记得更久。</p>

<h2 id="tools">二、留在桌面上的工具</h2>
<ul>
  <li><strong>Obsidian</strong>——所有笔记的最终归宿。纯文本、可迁移，不把我锁在某个云端。界面不算漂亮，但足够安静。</li>
  <li><strong>Raycast</strong>——把「打开某个东西」这件事缩短到几个字母。真正的高效不是做得更多，而是少被打断。</li>
  <li><strong>Figma</strong>——画界面，也画一些没有用的东西。最近在用它排一本给朋友的小册子。</li>
  <li><strong>VS Code</strong>——没有惊喜，也没有惊吓。用了很多年，像一张坐惯了的椅子。</li>
</ul>
<p>今年卸载的工具比装上的多。我逐渐相信，工具的价值不在于它能做多少事，而在于它能否让你忘记它的存在。</p>

<h2 id="note">三、一条没有效率的笔记</h2>
<p>年中我建了一个叫「无用」的笔记库，专门放那些不能变成文章、不能放进作品集、也不能解决任何问题的东西：一段梦、一句在路边听到的话、一张拍糊了的照片。</p>
<blockquote><p>人需要一些完全不产出成果的时间，来确认自己不只是一个生产者。</p></blockquote>
<p>这个笔记库现在有 73 条。它没有标签体系，没有双向链接，也没有复盘。但我偶尔翻到，会觉得这一年没有白过。</p>
<hr>
<p>如果要用一句话总结今年：少读一点，少装一点，少证明一点。把省下来的力气，用来把手里的事做得更像自己。</p>
""",
    },
]

HEADER = r"""  <header class="site-header" id="top">
    <div class="header-inner">
      <a class="brand" href="../index.html" aria-label="墨屿首页">
        <span class="brand-mark" aria-hidden="true"><span>墨</span></span>
        <span class="brand-text">
          <strong>墨屿</strong>
          <small>MOYU / PERSONAL BLOG</small>
        </span>
      </a>

      <nav class="site-nav" id="site-nav" aria-label="主导航">
        <a href="../index.html#writing"><span class="nav-num">01</span>文章</a>
        <a href="../index.html#about"><span class="nav-num">02</span>关于</a>
        <a href="../index.html#now"><span class="nav-num">03</span>此刻</a>
        <a class="nav-github" href="https://github.com/fit-lens" target="_blank" rel="noopener noreferrer">
          GitHub
          <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5"/></svg>
        </a>
      </nav>

      <div class="header-tools">
        <div class="theme-switch" role="group" aria-label="切换视觉主题">
          <button type="button" data-set-theme="tech" aria-pressed="true" title="科技风">
            <span class="theme-glyph" aria-hidden="true">⌁</span><span class="theme-label">科技</span>
          </button>
          <button type="button" data-set-theme="ink" aria-pressed="false" title="古风">
            <span class="theme-glyph" aria-hidden="true">墨</span><span class="theme-label">古风</span>
          </button>
          <button type="button" data-set-theme="pure" aria-pressed="false" title="简约风">
            <span class="theme-glyph" aria-hidden="true">○</span><span class="theme-label">简约</span>
          </button>
        </div>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="打开菜单">
          <span></span><span></span>
        </button>
      </div>
    </div>
  </header>"""

FOOTER = r"""  <footer class="site-footer">
    <div class="footer-inner">
      <div class="footer-brand">
        <span class="brand-mark brand-mark--small" aria-hidden="true"><span>墨</span></span>
        <div><strong>墨屿 MOYU</strong><p>在代码与山河之间，写一点慢的东西。</p></div>
      </div>
      <div class="footer-links">
        <a href="../index.html#writing">文章</a>
        <a href="../index.html#about">关于</a>
        <a href="https://github.com/fit-lens" target="_blank" rel="noopener noreferrer" data-github-link>GitHub</a>
        <a href="#top">回到顶部 ↑</a>
      </div>
      <p class="footer-copy">© 2026 MOYU STUDIO · DESIGNED &amp; BUILT WITH PATIENCE</p>
    </div>
  </footer>"""

PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN" data-theme="tech">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#05070d">
  <meta name="description" content="{{DESCRIPTION}}">
  <meta property="og:title" content="{{TITLE}} · 墨屿 MOYU">
  <meta property="og:description" content="{{DESCRIPTION}}">
  <meta property="og:type" content="article">
  <meta property="og:image" content="../assets/img/og-cover.png">
  <meta property="article:published_time" content="{{DATE}}">
  <title>{{TITLE}} · 墨屿 MOYU</title>
  <link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../assets/css/style.css">
  <script>
    (function () {
      try {
        var params = new URLSearchParams(window.location.search);
        var requested = params.get('theme');
        var saved = localStorage.getItem('moyu-theme');
        var valid = ['tech', 'ink', 'pure'];
        document.documentElement.dataset.theme = valid.indexOf(requested) > -1
          ? requested
          : (valid.indexOf(saved) > -1 ? saved : 'tech');
      } catch (e) { document.documentElement.dataset.theme = 'tech'; }
    })();
  </script>
</head>
<body class="article-page">
  <a class="skip-link" href="#main">跳到主要内容</a>
  <div class="read-progress" aria-hidden="true"></div>

  <div class="backdrop" aria-hidden="true">
    <canvas id="starfield"></canvas>
    <div class="ink-wash ink-wash--one"></div>
    <div class="ink-wash ink-wash--two"></div>
    <div class="ink-wash ink-wash--three"></div>
    <div class="pure-frame"></div>
    <div class="grain"></div>
  </div>

{{HEADER}}

  <main id="main" class="article-shell">
    <article class="article-main">
      <nav class="breadcrumb" aria-label="面包屑">
        <a href="../index.html">首页</a>
        <span aria-hidden="true">/</span>
        <a href="../index.html#writing">文章</a>
        <span aria-hidden="true">/</span>
        <span>{{CATEGORY}}</span>
      </nav>

      <header class="article-header">
        <p class="article-category">{{CATEGORY_EN}} / {{CATEGORY}}</p>
        <h1 class="article-title">{{TITLE}}</h1>
        <p class="article-subtitle">{{LEDE}}</p>
        <div class="article-meta">
          <span class="author">林墨</span>
          <span class="dot" aria-hidden="true"></span>
          <time datetime="{{DATE}}">{{DATE_DISPLAY}}</time>
          <span class="dot" aria-hidden="true"></span>
          <span>{{READ}} 分钟阅读</span>
          <span class="dot" aria-hidden="true"></span>
          <span>{{WORDS}} 字</span>
        </div>
      </header>

      <div class="article-banner" aria-hidden="true">
        <span class="banner-index">NO. {{INDEX}}</span>
        <span class="banner-tag">{{CATEGORY}}</span>
        <span class="banner-char">{{CHAR}}</span>
        <span class="banner-label">{{CATEGORY_EN}} / MOYU · {{YEAR}}</span>
      </div>

      <div class="prose">
{{BODY}}
      </div>

      <div class="article-tags" aria-label="文章标签">
{{TAGS}}
      </div>

      <div class="article-actions">
        <button class="share-btn" type="button" data-share>
          <svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="15" cy="4" r="2.2"/><circle cx="5" cy="10" r="2.2"/><circle cx="15" cy="16" r="2.2"/><path d="m7 9 6-3.5M7 11l6 3.5"/></svg>
          分享这篇文章
        </button>
        <small>LAST EDITED · {{DATE_DISPLAY}}</small>
      </div>

      <div class="author-box">
        <span class="author-avatar" aria-hidden="true">墨</span>
        <div>
          <h3>林墨 · LIN MO</h3>
          <p>写代码，也写字。关注前端、设计与那些让日常变慢一点的东西。这个博客是我的公开笔记本。</p>
        </div>
      </div>

      <nav class="article-nav" aria-label="文章导航">
{{NAV}}
      </nav>
    </article>

    <aside class="article-aside">
      <div class="toc">
        <p class="toc-title">ON THIS PAGE</p>
        <ul>
{{TOC}}
        </ul>
        <p class="toc-note">READ SLOWLY.<br>TAKE YOUR TIME.</p>
      </div>
    </aside>
  </main>

{{FOOTER}}

  <div class="toast" id="toast" role="status" aria-live="polite"></div>
  <button class="back-top" type="button" aria-label="回到顶部">
    <svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 16V4M5 9l5-5 5 5"/></svg>
  </button>

  <script type="application/ld+json">
{{JSONLD}}
  </script>
  <script src="../assets/js/main.js" defer></script>
</body>
</html>
"""


def word_count(body: str) -> int:
    text = re.sub(r"<[^>]+>", "", body)
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin = len(re.findall(r"[A-Za-z0-9]+", text))
    return cjk + latin


def get_toc(body: str) -> list[tuple[str, str]]:
    items = []
    for match in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', body):
        label = re.sub(r"<[^>]+>", "", match.group(2))
        items.append((match.group(1), html.unescape(label)))
    return items


def build() -> None:
    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    total = len(POSTS)

    for i, post in enumerate(POSTS):
        toc_items = get_toc(post["body"])
        toc = "\n".join(
            f'          <li><a href="#{anchor}">{html.escape(label)}</a></li>'
            for anchor, label in toc_items
        )
        tags = "\n".join(
            f'        <a class="tag" href="../index.html#writing">#{html.escape(tag)}</a>'
            for tag in post["tags"]
        )

        newer = POSTS[i - 1] if i > 0 else None
        older = POSTS[i + 1] if i + 1 < total else None
        nav_parts = []
        if older:
            nav_parts.append(
                f'        <a class="prev" href="{older["slug"]}.html"><span>PREV / 上一篇</span><strong>{html.escape(older["title"])}</strong></a>'
            )
        if newer:
            nav_parts.append(
                f'        <a class="next" href="{newer["slug"]}.html"><span>NEXT / 下一篇</span><strong>{html.escape(newer["title"])}</strong></a>'
            )
        if not nav_parts:
            nav_parts.append('        <a href="../index.html#writing"><span>ALL POSTS</span><strong>返回全部文章</strong></a>')

        jsonld = json.dumps(
            {
                "@context": "https://schema.org",
                "@type": "BlogPosting",
                "headline": post["title"],
                "description": post["excerpt"],
                "datePublished": post["date"],
                "author": {"@type": "Person", "name": "林墨"},
                "publisher": {"@type": "Organization", "name": "墨屿 MOYU"},
                "inLanguage": "zh-CN",
            },
            ensure_ascii=False,
            indent=2,
        )

        page = PAGE
        replacements = {
            "{{TITLE}}": html.escape(post["title"]),
            "{{DESCRIPTION}}": html.escape(post["excerpt"]),
            "{{LEDE}}": html.escape(post["lede"]),
            "{{CATEGORY}}": html.escape(post["category"]),
            "{{CATEGORY_EN}}": post["category_en"],
            "{{DATE}}": post["date"],
            "{{DATE_DISPLAY}}": post["date_display"],
            "{{YEAR}}": post["date"][:4],
            "{{READ}}": str(post["read"]),
            "{{WORDS}}": f"{word_count(post['body']):,}",
            "{{INDEX}}": f"{i + 1:02d}",
            "{{CHAR}}": post["char"],
            "{{BODY}}": post["body"].strip(),
            "{{TAGS}}": tags,
            "{{TOC}}": toc,
            "{{NAV}}": "\n".join(nav_parts),
            "{{HEADER}}": HEADER,
            "{{FOOTER}}": FOOTER,
            "{{JSONLD}}": jsonld,
        }
        for key, value in replacements.items():
            page = page.replace(key, value)

        out = POSTS_DIR / f"{post['slug']}.html"
        out.write_text(page, encoding="utf-8", newline="\n")
        print(f"built {out.relative_to(ROOT)}  ({word_count(post['body'])} chars)")


if __name__ == "__main__":
    build()
