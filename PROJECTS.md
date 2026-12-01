# 项目列表

<!-- projects.py 从 projects.json 生成, 不要手改. -->

在本仓库开「领取仓库」issue, 应用名填下面表里的 id.

- 热身赛项目谁都能领, 只能在热身赛时间内领.
- 正式赛项目只能在正式赛时间内领, 同一时间只归一个人: 有人领了, 别人就领不了, 直到他放弃, 或者他领了之后一直没有 push, 项目被收回.
- 不想做了, 开「放弃项目」issue: 仓库归档 (只读, 仍然公开), 正式赛项目回到列表.
- 想加项目, 开「提名项目」issue, 维护者审核后加进列表. 加进列表后的一段时间里只有提名人能领, 列表里写着到几点.

## 正式赛项目

领取时间: 2026-12-02 20:00 到 2026-12-10 23:59 (北京时间).

每人同时最多领着: 2026-12-02 20:00 起 1 个, 2026-12-04 00:00 起 2 个 (北京时间).

| id | 项目 | 档位 | 核心功能 |
|-|-|-|-|
| `hoppscotch` | [Hoppscotch](https://github.com/hoppscotch/hoppscotch) | A | 用应用说明里的本地登录方式登录；另开一个窗口也是已登录状态<br>在一个窗口新建集合并保存一个请求，另一个窗口不用刷新就出现这个集合<br>新建团队工作区并在里面建集合；切回个人工作区看不到它，切回团队又能看到<br>给集合建 Mock 服务器并给某个请求存一个示例响应；向 Mock 地址发请求，返回这个示例，Mock 日志里有这次调用<br>发过的请求出现在历史里；退出登录再登录，历史和环境变量都还在 |
| `documenso` | [Documenso](https://github.com/documenso/documenso) | A | 首次打开用本机账号登录（不依赖邮件），上传一个 PDF 新建文档<br>把自己加为签署人，放签名、姓名、日期字段，发送时选不发邮件；在文档列表点签署，手写签名后完成<br>再建一份有两个签署人的文档：在另一个窗口打开第二个签署人的签署链接并签完，文档状态变为已完成<br>下载已完成的 PDF：签名、姓名、日期在对应位置，末尾附签署证书页，用 PDF 阅读器能看到文档带数字签名<br>文档的审计日志列出创建、发送、打开、签署、完成各步 |
| `karakeep` | [Karakeep](https://github.com/karakeep-app/karakeep) | A | 注册登录<br>保存网页链接后，后台抓取完成就显示网页标题、描述和封面图（不要求网页截图）<br>保存文字笔记和图片<br>加标签，放进列表<br>搜索结果能匹配书签标题和正文 |
| `docmost` | [Docmost](https://github.com/docmost/docmost) | A | 首次创建工作区和管理员<br>新建空间和页面，块编辑器里插入图片、表格<br>两个窗口编辑同一页面，实时协同<br>页面树拖动调整顺序；编辑后等 1 分钟以上（应用把 PAGE_HISTORY_INTERVAL 设为 1m），页面历史里看到旧版本并能恢复<br>搜索页面正文里的英文关键词能找到该页面 |
| `teable` | [Teable](https://github.com/teableio/teable) | A | 注册账号（邮箱 + 密码，不需要邮件验证）并登录<br>新建空间、数据库和数据表，添加文本、数字、单选、日期字段并录入记录；在网格视图里筛选和排序<br>添加公式字段（如 数量×单价），再建第二张表用关联字段连起来并加汇总字段；改源数据后公式和汇总结果自动更新<br>两个窗口打开同一张表，一个窗口改单元格、加记录，另一个窗口实时看到<br>导入一个 CSV 文件生成新表，行数和列与文件一致；新建看板视图按单选字段分列 |
| `formbricks` | [Formbricks](https://github.com/formbricks/formbricks) | A | 首次打开按引导注册管理员（不需要邮件验证）并创建组织和工作区<br>新建链接问卷，加单选、评分、开放文本三道题并发布<br>在应用里打开问卷链接（另一个窗口），填写并提交两份答卷<br>问卷汇总页显示答卷数和每道题的统计，答卷列表能看到每份答卷的内容<br>按某道题的答案筛选答卷，再把答卷导出为 CSV |
| `grist` | [Grist](https://github.com/gristlabs/grist-core) | A | 新建文档，加一张表和几列，录入几行数据；关闭应用重开后数据还在<br>加一个公式列（如 $单价 * $数量），每行自动算出结果；改原始数据后公式列跟着变<br>两个窗口打开同一文档，一边改单元格，另一边实时更新<br>按某列排序并加筛选条件，保存视图；重开文档后排序和筛选仍在<br>导入一个 CSV 文件生成新表，列和数据正确；再把表导出为 XLSX 并下载 |
| `onlyoffice` | [ONLYOFFICE Docs](https://github.com/ONLYOFFICE/DocumentServer) | A | 新建一个文档，输入文字、设标题和加粗、插入本机图片和一个 3×3 表格，保存后关掉应用再打开，内容和格式都在<br>新建一个表格，填几个数字并用 =SUM() 和 =AVERAGE() 算出正确结果，保存后重开公式和结果都在<br>新建一个演示文稿，加三页幻灯片（标题、文字、图片），保存后重开页数和内容不变，能从头放映<br>从本机导入一个 docx 和一个 xlsx，打开后内容正确可编辑；改动后分别下载为 docx/xlsx 和 PDF，到本机用别的软件打开内容一致<br>开两个窗口打开同一个文档，一个窗口输入的文字几秒内出现在另一个窗口，并显示另一位编辑者 |
| `homarr` | [Homarr](https://github.com/homarr-labs/homarr) | A | 首次引导创建管理员<br>新建看板，加入应用、书签、时钟等组件并调整布局<br>添加一个指向 https://github.com 的应用磁贴，1 分钟内显示在线；指向一个不存在的地址显示离线<br>多个看板之间切换，设为首页<br>新建用户并加入一个组，给该组授予某看板的权限，用新用户登录后只能看到这个看板 |
| `rallly` | [Rallly](https://github.com/lukevella/rallly) | A | 首次打开即以本机所有者身份进入（不依赖邮件），新建日期投票并选多个候选时间<br>在另一个窗口打开分享链接，以新参与者名字投票<br>发起人看到投票汇总并选定最终时间<br>在投票下留言评论 |
| `excalidraw` | [Excalidraw](https://github.com/excalidraw/excalidraw) | B | 两个窗口加入同一协作房间：一个窗口画的图形和鼠标指针实时出现在另一个窗口<br>在协作房间里插入一张本地图片，另一个窗口也显示出这张图片<br>关掉所有窗口后重开应用，用同一个房间链接再加入，之前画的内容（含图片）还在<br>生成只读分享链接，清空画布后在应用里打开这个链接，原图完整恢复（含图片）<br>在一个窗口停止协作，确认后本窗口保留当前画面，另一个窗口不再收到它的改动 |
| `strapi` | [Strapi](https://github.com/strapi/strapi) | B | 首次创建管理员进入后台<br>用内容类型构建器新建一个集合类型（含文本、富文本、媒体字段），保存后应用自动重启，内容管理器里出现这个类型<br>新建、编辑、发布条目，上传图片到媒体库<br>在应用内的 API 文档页（官方 documentation 插件）请求 GET /api/<集合>，返回已发布的条目，草稿不出现<br>把已发布条目改了只存草稿，接口仍返回旧版本；再次发布后返回新版本 |
| `ghost` | [Ghost](https://github.com/TryGhost/Ghost) | B | 首次进入创建站点和管理员<br>编辑器里写文章、插入图片、发布，在应用里打开站点首页能看到文章和图片<br>新建页面和标签，文章按标签归类<br>改站点标题和强调色，站点首页随之生效<br>后台新增会员并在列表里看到（不含发邮件） |
| `trilium` | [Trilium Notes](https://github.com/TriliumNext/Trilium) | B | 首次打开选「新建文档」并设置密码；关掉应用再打开，要用这个密码登录<br>新建文本笔记和子笔记，拖动调整层级<br>富文本编辑，插入图片和代码块<br>全文搜索能搜到笔记正文里的词（不只是标题）<br>查看笔记修订历史并恢复旧版本 |
| `wekan` | [WeKan](https://github.com/wekan/wekan) | B | 注册本地账号并登录（不配邮件也能注册）<br>新建看板，加列表和卡片，把卡片拖到另一个列表，重开应用后位置不变<br>两个窗口打开同一看板：一个窗口新建或移动卡片，另一个窗口不刷新就跟着变<br>卡片上加标签、截止日期、清单和评论，上传一张图片附件后卡片上能看到<br>按标签筛选卡片，只显示带这个标签的卡片 |
| `linkwarden` | [Linkwarden](https://github.com/linkwarden/linkwarden) | B | 注册账号（用户名 + 密码）并登录<br>新建集合和子集合，添加书签并填写名称、描述、标签；按标签筛选、按关键字搜索都能找到它<br>上传一张本地图片和一个 PDF 作为书签：图片在列表里有预览图，两者点开都能在应用里查看<br>导入浏览器导出的书签 HTML 文件，书签按原来的文件夹出现在集合里<br>把集合共享给另一个注册用户并只给查看权限，换那个账号登录后能看到集合但不能编辑；把集合设为公开，退出登录后在应用里打开公开链接能只读浏览 |
| `audiobookshelf` | [Audiobookshelf](https://github.com/advplyr/audiobookshelf) | B | 首次创建管理员（设密码），新建有声书库，目录放在应用数据目录下<br>通过上传页上传一本 MP3 有声书（评测方提供样本），扫描后显示书目、封面、章节<br>播放 MP3，进度自动保存，重开后从上次位置继续<br>修改书目元数据（标题、作者）并保存<br>新建合集，把书加进去 |
| `habitica` | [Habitica](https://github.com/HabitRPG/habitica) | B | 用用户名、邮箱和密码注册本地账号（不发邮件），退出后能重新登录<br>新建习惯、每日任务、待办；勾选待办后顶栏的经验和金币增加，关掉应用再打开数值不丢<br>新建一个 10 金币的自定义奖励并兑换，金币减少 10；金币不够时兑换失败<br>给待办加清单子项和标签，按标签筛选只显示带这个标签的任务<br>新建队伍并在队伍聊天里发一条消息；在另一个窗口打开队伍页面能看到这条消息 |
| `cryptpad` | [CryptPad](https://github.com/cryptpad/cryptpad) | B | 注册账号（用户名 + 密码）并登录；退出后再用同一账号登录，云盘里的文档都在<br>新建富文本文档，输入文字并设置加粗、列表等格式；关闭应用重开后从云盘打开，内容还在<br>两个窗口登录同一账号、打开同一文档，一边输入另一边实时出现<br>新建电子表格，填几个数并写求和公式，重开后数据和计算结果都在<br>新建看板，加列和卡片并把卡片拖到另一列，另一个窗口实时看到变化 |
| `actual-budget` | [Actual Budget](https://github.com/actualbudget/actual) | B | 首次打开设置服务器密码并登录（服务器就是应用自带的后端，不用填地址），退出后要输密码才能再进；不能选「Don't use a server」<br>新建预算、添加账户、录入交易，按分类分配预算，余额结转到下个月<br>导入 CSV 或 OFX 交易文件<br>报表（净资产、现金流）正常显示<br>文件列表里这个预算显示为已同步；关闭文件并删除本机副本，再从文件列表下载打开，账户和交易都还在 |
| `unleash` | [Unleash](https://github.com/Unleash/unleash) | B | 用默认管理员 admin / unleash4all 登录<br>在 Default 项目里新建功能开关，在 development 环境里打开、关闭<br>添加 Gradual rollout 策略并设置百分比，再加约束 userId IN [指定值]<br>在 Playground 输入上下文，看到开关的计算结果<br>创建 API 令牌 |
| `ghostfolio` | [Ghostfolio](https://github.com/ghostfolio/ghostfolio) | B | 点 Get started 生成安全令牌，退出后用令牌重新登录；第一个用户自动成为管理员<br>新建账户，添加买入、卖出交易（股票、ETF）<br>总览显示持仓、市值和收益<br>导出 JSON 后删除一条交易，再导入恢复<br>分析页图表正常显示 |
| `hedgedoc` | [HedgeDoc](https://github.com/hedgedoc/hedgedoc) | B | 新建笔记，左边编辑右边实时预览 Markdown<br>两个窗口编辑同一篇笔记，内容实时同步<br>上传图片插入笔记，正常显示（存本地）<br>以只读发布页和幻灯片模式查看<br>注册登录后在历史列表看到自己的笔记 |
| `spacedeck` | [Spacedeck](https://github.com/spacedeck/spacedeck-open) | B | 用邀请码（默认 top-sekrit）注册登录，新建空间<br>在空间里加文字、便签、形状，上传图片，并能移动、缩放<br>两个窗口打开同一空间，改动实时同步<br>新建文件夹整理空间 |
| `uptime-kuma` | [Uptime Kuma](https://github.com/louislam/uptime-kuma) | B | 首次进入选择 SQLite 数据库，创建管理员账号<br>添加 HTTP(s) 监控，状态和响应时间图表实时刷新<br>添加「关键字」监控和 DNS 监控（用公共解析器如 1.1.1.1 查 A 记录）各一个，结果正确；不验 Ping 监控<br>暂停、恢复、删除监控<br>新建状态页，选几个监控项发布并能打开 |
| `convertx` | [ConvertX](https://github.com/C4illin/ConvertX) | B | 注册登录<br>PNG 转 WebP（vips 或 ffmpeg）并下载结果<br>Markdown 转 DOCX（pandoc）<br>MP4 转 MP3（ffmpeg）<br>历史记录里看到转换过的文件并能重新下载 |
| `homepage` | [Homepage](https://github.com/gethomepage/homepage) | C | 按 services.yaml 显示服务分组和卡片<br>书签（bookmarks.yaml）显示并能点开<br>搜索小组件输入关键字出现联想建议（由后端代理）<br>服务卡片显示 siteMonitor 响应时间（不验 ping）<br>resources 小组件显示本机 CPU、内存、磁盘 |
| `dashy` | [Dashy](https://github.com/lissy93/dashy) | C | 按配置显示分组和应用磁贴，点击能打开链接<br>在界面里增删磁贴并选「保存到磁盘」（写回 conf.yml）；在设置里清掉本地改动后刷新，改动仍在<br>状态检查：磁贴显示在线或离线（走后端，不验 ping）<br>系统信息小组件显示主机内存、运行时长（来自后端）<br>切换主题；搜索栏能过滤磁贴 |
| `node-red` | [Node-RED](https://github.com/node-red/node-red) | C | 编辑器里拖入 inject 和 debug 节点连线、部署，点 inject 在调试面板看到输出<br>加 function 节点改写消息（代码编辑器能正常输入），输出正确<br>用 http request 节点请求外网接口，调试面板显示返回内容<br>导出流程为 JSON 再导入，流程一致<br>重开应用后已部署的流程还在 |
| `etherpad` | [Etherpad](https://github.com/ether/etherpad) | C | 新建 pad，输入文字并设置加粗、列表等格式<br>两个窗口打开同一个 pad，一边输入另一边实时出现<br>时间滑块回放历史版本<br>导出为 HTML 和纯文本<br>聊天框发的消息另一个窗口收到 |
| `kutt` | [Kutt](https://github.com/thedevs-network/kutt) | C | 首次打开创建管理员并登录<br>输入长链接生成短链接，在应用里打开这个短链接会跳到原地址<br>自定义短链后缀；给短链设密码，打开时先要求输入密码<br>在列表里查看、编辑、删除自己的短链接<br>打开过的短链在统计页显示访问次数 |
| `browserquest` | [BrowserQuest](https://github.com/mozilla/BrowserQuest) | C | 输入名字进入地图，点击移动角色<br>打怪或开宝箱拿到装备，装备后外观变化<br>两个窗口用不同名字进入同一世界，能看见对方走动<br>聊天消息两边都收到<br>角色死亡后能复活继续 |
| `thelounge` | [The Lounge](https://github.com/thelounge/thelounge) | C | 添加 IRC 网络（如 Libera.Chat）并连接成功<br>加入频道，收发消息<br>关掉所有窗口再打开，之前加入的网络和频道自动重连，刚才的聊天记录还在<br>在应用里再添加一个连到同一网络的连接（换一个昵称），两个昵称互发私聊能收到<br>改设置（如主题）后保存生效 |
| `send` | [Send](https://github.com/timvisee/send) | C | 选文件上传，得到分享链接<br>应用内提供打开分享链接的入口，在另一个窗口打开链接下载，文件内容和原文件一致<br>设下载次数为 1，下载一次后链接失效；过期时间设 5 分钟，到期后失效<br>给分享加密码，不输密码打不开 |
| `zipline` | [Zipline](https://github.com/diced/zipline) | C | 首次创建管理员并登录后台<br>网页上传文件和图片，得到访问链接并能打开<br>创建短链接，在应用内打开短链接能跳到原地址<br>文件列表里搜索、删除文件，查看统计<br>新建文件夹整理文件 |
| `bytestash` | [ByteStash](https://github.com/jordan-dalby/ByteStash) | C | 注册第一个账号并登录<br>新建片段：标题、描述、多个代码文件，语法高亮正确<br>编辑、删除片段，重开应用后数据还在<br>按分类筛选、按关键字搜索<br>生成分享链接；退出登录后在应用里打开该链接，能只读查看且不能编辑 |
| `pigallery2` | [PiGallery 2](https://github.com/bpatrik/pigallery2) | C | 用默认管理员登录，图库目录指向应用自带的示例照片（或设置里指定的目录），扫描后按文件夹浏览缩略图<br>打开大图，左右切换，查看 EXIF 信息<br>按文件名、日期搜索照片<br>生成分享链接，退出登录后在应用里打开能查看 |
| `tiddlywiki` | [TiddlyWiki](https://github.com/TiddlyWiki/TiddlyWiki5) | C | 打开应用即是服务器版维基（侧栏有同步状态图标，不是单文件版的「保存」按钮）<br>新建、编辑、删除条目（含标签）后同步状态显示已保存；应用数据目录 tiddlers/ 下对应的 .tid 文件随之新建、更新、删除<br>两个窗口：窗口 A 新建条目，窗口 B 从服务器获取更新后出现该条目<br>拖入一张图片，作为单独文件保存，关闭所有窗口重开后仍正常显示<br>按标签查看，搜索能找到条目内容 |
| `whitebophir` | [WBO whiteboard](https://github.com/lovasoa/whitebophir) | C | 画笔、直线、矩形、文字工具都能画<br>橡皮擦可用<br>两个窗口打开同名白板，一边画另一边实时出现<br>画完等两三秒再关，重开后白板内容还在<br>把白板下载为 SVG 图片 |
| `cloudcmd` | [Cloud Commander](https://github.com/coderaiser/cloudcmd) | C | 双栏浏览目录，进入子目录、返回上级<br>新建文件和文件夹、重命名、删除<br>在两栏之间复制、移动文件<br>用内置编辑器打开文本文件，修改后保存<br>把本机文件上传到当前目录 |
| `agar-io-clone` | [Agar.io clone](https://github.com/owenashurst/agar.io-clone) | C | 输入昵称进入游戏，鼠标控制细胞移动<br>吃到地图上的食物后细胞变大，排行榜实时更新<br>开两个窗口进同一局，互相看得见；体积明显大的一方能吞掉小的一方<br>分裂（空格）和喷射质量（W）可用<br>游戏内聊天：一个窗口发的消息另一个窗口收到 |
| `raneto` | [Raneto](https://github.com/ryanlelek/Raneto) | C | 首页按目录列出文章，点开 Markdown 渲染正常<br>全文搜索能搜到文章正文里的词<br>用应用说明里给出的账号登录后，在线新建、编辑、删除文章，改动写回文件<br>新建分类（目录），导航里出现 |
| `tasks-md` | [Tasks.md](https://github.com/BaldissaraMatheus/Tasks.md) | C | 新建、重命名、删除看板列<br>新建卡片并拖到别的列，重开应用后位置不丢<br>卡片内容保存为应用数据目录下对应列文件夹里的 .md 文件<br>给卡片加标签，并按标签筛选 |
| `psitransfer` | [PsiTransfer](https://github.com/psi-4ward/psitransfer) | C | 选多个文件上传，显示进度，完成后得到下载链接<br>在应用里打开下载链接，能下载单个文件，也能打包下载 zip<br>设置下载密码，不输密码不能下载<br>设为一次性下载，下载一次后再打开链接提示已失效 |
