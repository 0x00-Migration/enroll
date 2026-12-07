# 项目列表

<!-- projects.py 从 projects.json 生成, 不要手改. -->

在本仓库开「领取仓库」issue, 应用名填下面表里的 id.

- 热身赛项目谁都能领, 只能在热身赛时间内领.
- 正式赛项目只能在正式赛时间内领, 同一时间最多 3 个人做: 满了别人就领不了, 直到有人放弃, 或者领了之后一直没有 push, 项目被收回.
- 不想做了, 开「放弃项目」issue: 仓库归档 (只读, 仍然公开), 正式赛项目回到列表.
- 想加项目, 开「提名项目」issue, 维护者审核后加进列表. 加进列表后的一段时间里只有提名人能领, 列表里写着到几点.

## 正式赛项目

领取时间: 2026-12-02 20:00 到 2026-12-10 23:59 (北京时间).

每人同时最多领着: 2026-12-02 20:00 起 3 个 (北京时间).

| id | 项目 | 档位 | 核心功能 |
|-|-|-|-|
| `onlyoffice` | [ONLYOFFICE Docs](https://github.com/ONLYOFFICE/DocumentServer) | A | 新建一个文档，输入文字、设标题和加粗、插入本机图片和一个 3×3 表格，保存后关掉应用再打开，内容和格式都在<br>新建一个表格，填几个数字并用 =SUM() 和 =AVERAGE() 算出正确结果，保存后重开公式和结果都在<br>新建一个演示文稿，加三页幻灯片（标题、文字、图片），保存后重开页数和内容不变，能从头放映<br>从本机导入一个 docx 和一个 xlsx，打开后内容正确可编辑；改动后分别下载为 docx/xlsx 和 PDF，到本机用别的软件打开内容一致<br>开两个窗口打开同一个文档，一个窗口输入的文字几秒内出现在另一个窗口，并显示另一位编辑者 |
| `langfuse` | [Langfuse](https://github.com/langfuse/langfuse) | A | 注册登录并建项目，拿到密钥<br>从测试页上报一条调用链，界面里出现<br>新建提示词并发布第二个版本<br>建数据集并给一条追踪打分 |
| `huly` | [Huly](https://github.com/hcengineering/platform) | A | 首次建工作区和账号<br>建项目和议题，看板拖动<br>两个窗口协同编辑文档<br>频道里聊天实时同步<br>全文搜索找到议题 |
| `affine` | [AFFiNE](https://github.com/toeverything/AFFiNE) | A | 注册登录<br>新建文档，用块编辑标题、列表、代码块<br>切到白板模式画图和便签<br>两个窗口协同编辑同一文档 |
| `puter` | [Puter](https://github.com/HeyPuter/puter) | A | 首次创建账号<br>桌面上建文件夹、上传、重命名、删除文件<br>用内置编辑器打开文本文件、修改并保存<br>两个窗口里文件变化实时同步 |
| `tooljet` | [ToolJet](https://github.com/ToolJet/ToolJet) | A | 创建工作区和管理员<br>拖组件搭一个表单应用<br>在内置数据库建表，表单写入后表格里查到<br>发布后在另一个窗口使用 |
| `novu` | [Novu](https://github.com/novuhq/novu) | A | 注册登录<br>建一个站内信通知工作流<br>从测试页触发，收件箱实时收到<br>改订阅者偏好后不再收到 |
| `sim` | [Sim](https://github.com/simstudioai/sim) | A | 注册登录<br>画布上连起触发器、智能体、函数三个块<br>运行并看到每一步的输出<br>两个窗口协同编辑同一画布 |
| `teable` | [Teable](https://github.com/teableio/teable) | A | 注册账号（邮箱 + 密码，不需要邮件验证）并登录<br>新建空间、数据库和数据表，添加文本、数字、单选、日期字段并录入记录；在网格视图里筛选和排序<br>添加公式字段（如 数量×单价），再建第二张表用关联字段连起来并加汇总字段；改源数据后公式和汇总结果自动更新<br>两个窗口打开同一张表，一个窗口改单元格、加记录，另一个窗口实时看到<br>导入一个 CSV 文件生成新表，行数和列与文件一致；新建看板视图按单选字段分列 |
| `grist` | [Grist](https://github.com/gristlabs/grist-core) | A | 新建文档，加一张表和几列，录入几行数据；关闭应用重开后数据还在<br>加一个公式列（如 $单价 * $数量），每行自动算出结果；改原始数据后公式列跟着变<br>两个窗口打开同一文档，一边改单元格，另一边实时更新<br>按某列排序并加筛选条件，保存视图；重开文档后排序和筛选仍在<br>导入一个 CSV 文件生成新表，列和数据正确；再把表导出为 XLSX 并下载 |
| `webstudio` | [Webstudio](https://github.com/webstudio-is/webstudio) | A | 本地登录<br>新建项目，拖入文字、图片、按钮<br>改样式，画布实时变化<br>新建第二个页面并加导航链接<br>导出静态站点 |
| `oneuptime` | [OneUptime](https://github.com/OneUptime/oneuptime) | A | 注册登录<br>新建对测试接口的 HTTP 监控<br>监控失败时自动建故障<br>建状态页显示监控 |
| `bigcapital` | [Bigcapital](https://github.com/bigcapitalhq/bigcapital) | A | 注册并建组织<br>添加客户，开一张发票<br>登记收款<br>资产负债表和利润表里看到这笔业务<br>导出发票 PDF |
| `snapotter` | [SnapOtter](https://github.com/snapotter-hq/SnapOtter) | A | 上传图片压缩并换格式<br>合并两个 PDF<br>把一段视频转成另一种格式<br>批量任务的进度实时显示 |
| `excalidraw` | [Excalidraw](https://github.com/excalidraw/excalidraw) | A | 两个窗口加入同一协作房间：一个窗口画的图形和鼠标指针实时出现在另一个窗口<br>在协作房间里插入一张本地图片，另一个窗口也显示出这张图片<br>关掉所有窗口后重开应用，用同一个房间链接再加入，之前画的内容（含图片）还在<br>生成只读分享链接，清空画布后在应用里打开这个链接，原图完整恢复（含图片）<br>在一个窗口停止协作，确认后本窗口保留当前画面，另一个窗口不再收到它的改动 |
| `immich` | [Immich](https://github.com/immich-app/immich) | A | 首次创建管理员<br>网页上传照片和视频，生成缩略图、视频可播放<br>时间线浏览并查看 EXIF<br>建相册并分享给另一个用户 |
| `hoppscotch` | [Hoppscotch](https://github.com/hoppscotch/hoppscotch) | A | 用应用说明里的本地登录方式登录；另开一个窗口也是已登录状态<br>在一个窗口新建集合并保存一个请求，另一个窗口不用刷新就出现这个集合<br>新建团队工作区并在里面建集合；切回个人工作区看不到它，切回团队又能看到<br>给集合建 Mock 服务器并给某个请求存一个示例响应；向 Mock 地址发请求，返回这个示例，Mock 日志里有这次调用<br>发过的请求出现在历史里；退出登录再登录，历史和环境变量都还在 |
| `strapi` | [Strapi](https://github.com/strapi/strapi) | A | 首次创建管理员进入后台<br>用内容类型构建器新建一个集合类型（含文本、富文本、媒体字段），保存后应用自动重启，内容管理器里出现这个类型<br>新建、编辑、发布条目，上传图片到媒体库<br>在应用内的 API 文档页（官方 documentation 插件）请求 GET /api/<集合>，返回已发布的条目，草稿不出现<br>把已发布条目改了只存草稿，接口仍返回旧版本；再次发布后返回新版本 |
| `twenty` | [Twenty](https://github.com/twentyhq/twenty) | A | 创建工作区和账号<br>新建公司、联系人、商机并关联<br>看板上拖动商机改阶段<br>加一个自定义字段并填值<br>导入一份 CSV |
| `jellyfin` | [Jellyfin](https://github.com/jellyfin/jellyfin) | A | 首次向导创建管理员和媒体库<br>扫描出一部电影并显示信息<br>直接播放这部电影并拖动进度<br>新建用户并限制它能看的媒体库 |
| `paperless` | [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | A | 创建管理员并登录<br>上传一份扫描 PDF，OCR 完成后能搜到其中的文字<br>给文档加标签、通讯方、类型<br>建匹配规则，新导入的文档自动打标签 |
| `librechat` | [LibreChat](https://github.com/LibreChat-AI/LibreChat) | A | 注册登录<br>选模型发消息，回复流式出现<br>搜索找到之前的会话<br>新建一个预设并用它对话 |
| `rocketchat` | [Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) | A | 首次建管理员<br>建频道，两个窗口实时聊天<br>私信、讨论串、表情回应<br>上传一个文件并下载 |
| `jan` | [Jan](https://github.com/janhq/jan) | A | 看到随包的模型并加载<br>发消息，回复流式出现<br>新建、重命名、删除会话<br>调整温度等参数后生效 |
| `wekan` | [WeKan](https://github.com/wekan/wekan) | A | 注册本地账号并登录（不配邮件也能注册）<br>新建看板，加列表和卡片，把卡片拖到另一个列表，重开应用后位置不变<br>两个窗口打开同一看板：一个窗口新建或移动卡片，另一个窗口不刷新就跟着变<br>卡片上加标签、截止日期、清单和评论，上传一张图片附件后卡片上能看到<br>按标签筛选卡片，只显示带这个标签的卡片 |
| `etherpad` | [Etherpad](https://github.com/ether/etherpad) | A | 新建 pad，输入文字并设置加粗、列表等格式<br>两个窗口打开同一个 pad，一边输入另一边实时出现<br>时间滑块回放历史版本<br>导出为 HTML 和纯文本<br>聊天框发的消息另一个窗口收到 |
| `trek` | [TREK](https://github.com/liketrek/TREK) | A | 注册登录<br>新建行程并按天添加地点<br>记录预算和一条预订<br>两个窗口同时编辑行程，改动实时出现 |
| `peertube` | [PeerTube](https://github.com/Chocobozzz/PeerTube) | A | 管理员登录<br>上传视频并等转码完成<br>播放并拖动进度<br>建频道和播放列表<br>发评论 |
| `audiobookshelf` | [Audiobookshelf](https://github.com/advplyr/audiobookshelf) | A | 首次创建管理员（设密码），新建有声书库，目录放在应用数据目录下<br>通过上传页上传一本 MP3 有声书（评测方提供样本），扫描后显示书目、封面、章节<br>播放 MP3，进度自动保存，重开后从上次位置继续<br>修改书目元数据（标题、作者）并保存<br>新建合集，把书加进去 |
| `misskey` | [Misskey](https://github.com/misskey-dev/misskey) | A | 第一个账号成为管理员<br>发帖、带图、回复、表情回应<br>两个窗口里时间线实时更新<br>关注另一个账号，对方收到通知 |
| `gauzy` | [Ever Gauzy](https://github.com/ever-co/ever-gauzy) | A | 首次创建组织和管理员<br>添加员工和客户<br>开计时器记录工时，工时表里看到<br>给客户开一张发票 |
| `cryptpad` | [CryptPad](https://github.com/cryptpad/cryptpad) | A | 注册账号（用户名 + 密码）并登录；退出后再用同一账号登录，云盘里的文档都在<br>新建富文本文档，输入文字并设置加粗、列表等格式；关闭应用重开后从云盘打开，内容还在<br>两个窗口登录同一账号、打开同一文档，一边输入另一边实时出现<br>新建电子表格，填几个数并写求和公式，重开后数据和计算结果都在<br>新建看板，加列和卡片并把卡片拖到另一列，另一个窗口实时看到变化 |
| `openpanel` | [OpenPanel](https://github.com/Openpanel-dev/openpanel) | A | 注册登录并建项目<br>测试页上报事件，实时面板出现<br>建一个两步漏斗报表<br>查看一个用户的画像 |
| `tianji` | [Tianji](https://github.com/msgbyte/tianji) | A | 注册登录<br>添加网站，测试页上报访问<br>新建对测试接口的 HTTP 监控<br>建状态页并显示监控结果 |
| `saltcorn` | [Saltcorn](https://github.com/saltcorn/saltcorn) | A | 首次启动创建管理员<br>新建表和几个字段<br>建列表视图和编辑表单视图<br>建页面把两个视图放在一起，能录入和查看数据 |
| `growi` | [GROWI](https://github.com/growilabs/growi) | A | 安装时建管理员<br>建父页面和子页面<br>两个窗口协同编辑同一页面<br>上传附件并评论 |
| `crowi` | [Crowi](https://github.com/crowi/crowi) | A | 首次建管理员<br>建页面和子页面<br>两个窗口协同编辑<br>查看历史版本 |
| `motrix` | [Motrix](https://github.com/agalwood/Motrix) | B | 添加一个下载链接，进度和速度实时显示<br>暂停、继续、删除任务<br>完成后在已完成列表里打开文件<br>改下载目录和同时下载数 |
| `ghost` | [Ghost](https://github.com/TryGhost/Ghost) | B | 首次进入创建站点和管理员<br>编辑器里写文章、插入图片、发布，在应用里打开站点首页能看到文章和图片<br>新建页面和标签，文章按标签归类<br>改站点标题和强调色，站点首页随之生效<br>后台新增会员并在列表里看到（不含发邮件） |
| `calcom` | [Cal.diy](https://github.com/calcom/cal.diy) | B | 注册并设置可预约时间<br>新建一个活动类型<br>在另一个窗口打开预约页并预约<br>预约出现在列表里，能改期和取消 |
| `siyuan` | [SiYuan](https://github.com/siyuan-note/siyuan) | B | 新建笔记本和文档<br>用块编辑标题、列表、代码块<br>用 (( 引用另一篇文档的块，反链里出现<br>全文搜索找到内容 |
| `spacedrive` | [Spacedrive](https://github.com/spacedriveapp/spacedrive) | B | 新建库并添加一个位置（目录）<br>索引完成后浏览文件和缩略图<br>打开一个文件查看详情和预览<br>搜索找到文件 |
| `trilium` | [Trilium Notes](https://github.com/TriliumNext/Trilium) | B | 首次打开选「新建文档」并设置密码；关掉应用再打开，要用这个密码登录<br>新建文本笔记和子笔记，拖动调整层级<br>富文本编辑，插入图片和代码块<br>全文搜索能搜到笔记正文里的词（不只是标题）<br>查看笔记修订历史并恢复旧版本 |
| `docmost` | [Docmost](https://github.com/docmost/docmost) | B | 首次创建工作区和管理员<br>新建空间和页面，块编辑器里插入图片、表格<br>两个窗口编辑同一页面，实时协同<br>页面树拖动调整顺序；编辑后等 1 分钟以上（应用把 PAGE_HISTORY_INTERVAL 设为 1m），页面历史里看到旧版本并能恢复<br>搜索页面正文里的英文关键词能找到该页面 |
| `formbricks` | [Formbricks](https://github.com/formbricks/formbricks) | B | 首次打开按引导注册管理员（不需要邮件验证）并创建组织和工作区<br>新建链接问卷，加单选、评分、开放文本三道题并发布<br>在应用里打开问卷链接（另一个窗口），填写并提交两份答卷<br>问卷汇总页显示答卷数和每道题的统计，答卷列表能看到每份答卷的内容<br>按某道题的答案筛选答卷，再把答卷导出为 CSV |
| `hedgedoc` | [HedgeDoc](https://github.com/hedgedoc/hedgedoc) | B | 新建笔记，左边编辑右边实时预览 Markdown<br>两个窗口编辑同一篇笔记，内容实时同步<br>上传图片插入笔记，正常显示（存本地）<br>以只读发布页和幻灯片模式查看<br>注册登录后在历史列表看到自己的笔记 |
| `pokemon-showdown` | [Pokémon Showdown](https://github.com/smogon/pokemon-showdown) | B | 两个窗口用不同名字进入<br>一方发起随机对战，另一方接受<br>双方选招式，回合结算正确显示<br>在大厅聊天室发消息，对方看到 |
| `kener` | [Kener](https://github.com/rajnandan1/kener) | B | 管理员登录<br>新建对测试接口的 HTTP 监控<br>状态页显示可用率<br>登记一次故障并在状态页显示 |
| `colanode` | [Colanode](https://github.com/colanode/colanode) | B | 注册登录并建工作区<br>两个窗口在频道里实时聊天<br>新建文档并协同编辑<br>建一个数据库视图并加几行 |
| `worklenz` | [Worklenz](https://github.com/Worklenz/worklenz) | B | 注册登录<br>新建项目和任务<br>在看板、列表、甘特之间切换<br>记录工时并在报表里看到 |
| `gladys` | [Gladys](https://github.com/GladysAssistant/Gladys) | B | 首次启动创建账号和房屋<br>在房屋里新建房间<br>建场景：每天定时触发，给自己发一条消息，在消息页收到<br>在仪表盘加一个部件并保存布局，重开后还在 |
| `usertour` | [Usertour](https://github.com/usertour/usertour) | B | 注册登录<br>新建一个三步引导流程<br>测试页满足条件时弹出引导<br>看到这次引导的完成情况 |
| `coraltalk` | [Coral Talk](https://github.com/coralproject/talk) | B | 安装时建站点和管理员<br>测试文章页发评论和回复<br>另一个窗口里新评论实时出现<br>在审核队列里拒绝一条评论 |
| `norish` | [Norish](https://github.com/norish-recipes/norish) | B | 注册登录<br>手动新建一份菜谱<br>把菜谱排进周菜单，生成购物清单<br>两个窗口里勾选购物清单，实时同步 |
| `haven` | [Haven](https://github.com/ancsemi/Haven) | B | 两个账号注册<br>建服务器和频道<br>两个窗口实时聊天、发图片<br>私信对方 |
| `ytdlp` | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | B | 贴一个网址，列出标题和可选格式<br>选格式下载，进度实时显示<br>只下载音频存成 MP3<br>下载历史里能打开已下载的文件 |
| `uptime-kuma` | [Uptime Kuma](https://github.com/louislam/uptime-kuma) | B | 首次进入选择 SQLite 数据库，创建管理员账号<br>添加 HTTP(s) 监控，状态和响应时间图表实时刷新<br>添加「关键字」监控和 DNS 监控（用公共解析器如 1.1.1.1 查 A 记录）各一个，结果正确；不验 Ping 监控<br>暂停、恢复、删除监控<br>新建状态页，选几个监控项发布并能打开 |
| `vaultwarden` | [Vaultwarden](https://github.com/dani-garcia/vaultwarden) | B | 注册账号并设主密码<br>新建登录条目和安全笔记<br>锁定后解锁，条目还在<br>建组织并共享一个条目 |
| `gitea` | [Gitea](https://github.com/go-gitea/gitea) | B | 安装页完成初始化并创建管理员<br>新建仓库并在网页上新建、编辑一个文件<br>新建议题并评论<br>建分支、改文件、发合并请求并合并 |
| `joplin` | [Joplin](https://github.com/laurent22/joplin) | B | 新建笔记本和 Markdown 笔记<br>加标签并按标签筛选<br>插入一张图片附件<br>全文搜索找到笔记 |
| `photoprism` | [PhotoPrism](https://github.com/photoprism/photoprism) | B | 管理员登录<br>上传照片并完成索引，显示缩略图和 EXIF<br>建相册并加入照片<br>按日期和关键字搜索 |
| `insomnia` | [Insomnia](https://github.com/Kong/insomnia) | B | 新建集合和请求，对应用自带测试接口发 GET、POST<br>用环境变量替换地址<br>查看响应体、头和耗时<br>重开后集合和历史都在 |
| `yaak` | [Yaak](https://github.com/mountain-loop/yaak) | B | 新建工作区和请求，对测试接口发请求<br>用环境变量<br>发一个 WebSocket 请求并收到消息<br>重开后工作区都在 |
| `maxun` | [Maxun](https://github.com/getmaxun/maxun) | B | 注册登录<br>对测试页录制一个抓取列表的机器人<br>运行后得到表格数据并导出 CSV<br>设成定时运行 |
| `documenso` | [Documenso](https://github.com/documenso/documenso) | B | 首次打开用本机账号登录（不依赖邮件），上传一个 PDF 新建文档<br>把自己加为签署人，放签名、姓名、日期字段，发送时选不发邮件；在文档列表点签署，手写签名后完成<br>再建一份有两个签署人的文档：在另一个窗口打开第二个签署人的签署链接并签完，文档状态变为已完成<br>下载已完成的 PDF：签名、姓名、日期在对应位置，末尾附签署证书页，用 PDF 阅读器能看到文档带数字签名<br>文档的审计日志列出创建、发送、打开、签署、完成各步 |
| `nodebb` | [NodeBB](https://github.com/NodeBB/NodeBB) | B | 安装时创建管理员<br>建版块，发主题和回复<br>两个窗口里新回复实时出现<br>给另一个用户发私信并收到通知 |
| `unleash` | [Unleash](https://github.com/Unleash/unleash) | B | 用默认管理员 admin / unleash4all 登录<br>在 Default 项目里新建功能开关，在 development 环境里打开、关闭<br>添加 Gradual rollout 策略并设置百分比，再加约束 userId IN [指定值]<br>在 Playground 输入上下文，看到开关的计算结果<br>创建 API 令牌 |
| `habitica` | [Habitica](https://github.com/HabitRPG/habitica) | B | 用用户名、邮箱和密码注册本地账号（不发邮件），退出后能重新登录<br>新建习惯、每日任务、待办；勾选待办后顶栏的经验和金币增加，关掉应用再打开数值不丢<br>新建一个 10 金币的自定义奖励并兑换，金币减少 10；金币不够时兑换失败<br>给待办加清单子项和标签，按标签筛选只显示带这个标签的任务<br>新建队伍并在队伍聊天里发一条消息；在另一个窗口打开队伍页面能看到这条消息 |
| `automatisch` | [Automatisch](https://github.com/automatisch/automatisch) | B | 首次创建管理员<br>建流程：网络钩子触发后格式化数据<br>调用钩子后执行记录里出现这次运行<br>建一个定时触发的流程并按时运行 |
| `rybbit` | [Rybbit](https://github.com/rybbit-io/rybbit) | B | 注册登录<br>添加网站并拿到跟踪脚本<br>打开测试页，实时面板出现访问<br>按页面、来源等维度筛选 |
| `kavita` | [Kavita](https://github.com/Kareadita/Kavita) | B | 首次创建管理员<br>添加书库并扫描出一本 EPUB 和一本 CBZ<br>阅读 EPUB，关掉再开回到上次的位置<br>建书单并加入书 |
| `sparkyfitness` | [SparkyFitness](https://github.com/CodeWithCJ/SparkyFitness) | B | 注册登录<br>记录一天的三餐和热量<br>记录运动和体重<br>按周查看报表 |
| `xyops` | [xyOps](https://github.com/pixlcore/xyops) | B | 管理员登录<br>新建任务并按计划执行<br>建一个串起两个任务的工作流并运行<br>实时日志和历史记录 |
| `homarr` | [Homarr](https://github.com/homarr-labs/homarr) | B | 首次引导创建管理员<br>新建看板，加入应用、书签、时钟等组件并调整布局<br>添加一个指向 https://github.com 的应用磁贴，1 分钟内显示在线；指向一个不存在的地址显示离线<br>多个看板之间切换，设为首页<br>新建用户并加入一个组，给该组授予某看板的权限，用新用户登录后只能看到这个看板 |
| `padloc` | [Padloc](https://github.com/padloc/padloc) | B | 注册账号并设主密码<br>新建保险库和一个登录条目<br>锁定后用主密码解锁，条目还在<br>生成一个随机密码 |
| `namviek` | [Namviek](https://github.com/hudy9x/namviek) | B | 注册登录<br>新建项目和任务<br>在看板和日历视图之间切换<br>两个窗口里改动实时同步 |
| `litlyx` | [Litlyx](https://github.com/Litlyx/litlyx) | B | 注册登录并建项目<br>测试页上报访问和一个自定义事件<br>实时面板看到<br>自定义事件报表里看到 |
| `cytube` | [CyTube](https://github.com/calzoneman/sync) | B | 注册并建频道<br>把一个视频直链加入播放列表<br>两个窗口进同一频道，播放进度同步<br>频道里聊天 |
| `trudesk` | [Trudesk](https://github.com/polonel/trudesk) | B | 安装时建管理员<br>客户账号提交工单<br>客服分配、回复、改状态<br>另一个窗口里工单实时更新 |
| `swetrix` | [Swetrix](https://github.com/Swetrix/swetrix) | B | 注册登录<br>添加项目，测试页上报访问<br>实时面板看到访问<br>测试页抛一个错误，报错页记录到 |
| `spacedeck` | [Spacedeck](https://github.com/spacedeck/spacedeck-open) | B | 用邀请码（默认 top-sekrit）注册登录，新建空间<br>在空间里加文字、便签、形状，上传图片，并能移动、缩放<br>两个窗口打开同一空间，改动实时同步<br>新建文件夹整理空间 |
| `hugo` | [Hugo](https://github.com/gohugoio/hugo) | B | 新建站点并选主题<br>新建文章并编辑 Markdown<br>预览里随保存自动刷新<br>构建出静态文件并能打开 |
| `tabby` | [Tabby](https://github.com/Eugeny/tabby) | B | 打开本地终端执行命令<br>开多个标签页并分屏<br>保存一个 SSH 配置并连上本机<br>换主题后保持 |
| `ffmpeg` | [FFmpeg](https://github.com/FFmpeg/FFmpeg) | B | 选一个视频文件，显示时长、分辨率、编码<br>转成另一种格式，进度实时显示，完成后能播放<br>按起止时间剪出一段<br>抽出音轨存成 MP3 |
| `memos` | [Memos](https://github.com/usememos/memos) | B | 首次注册成为管理员<br>写一条带 #标签 的备忘<br>给备忘附一张图片<br>按标签筛选、按关键字搜索 |
| `rclone` | [rclone](https://github.com/rclone/rclone) | B | 新建一个本地目录类型的远端<br>浏览远端的文件和目录<br>把一个目录同步到另一个远端，进度实时显示<br>查看传输历史和出错信息 |
| `whispercpp` | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | B | 上传一段英文录音并转写，进度实时显示<br>结果带时间戳，可复制<br>导出 SRT 字幕<br>选择语言转写中文录音 |
| `bruno` | [Bruno](https://github.com/usebruno/bruno) | B | 新建集合和请求，对测试接口发请求<br>用环境变量<br>写一个断言测试并看到通过<br>集合以 .bru 文件存在磁盘上，重开还在 |
| `reactiveresume` | [Reactive Resume](https://github.com/reactive-resume/reactive-resume) | B | 注册登录<br>新建简历并填写各个分区<br>切换模板，预览随之改变<br>导出 PDF<br>公开简历并在应用里打开公开链接 |
| `logseq` | [Logseq](https://github.com/logseq/logseq) | B | 新建图谱和页面<br>用大纲编辑块并缩进<br>用 [[页面]] 链接，反链里出现<br>日记页自动生成今天的日期<br>重开后内容都在 |
| `restic` | [restic](https://github.com/restic/restic) | B | 在本地目录初始化一个备份仓库<br>备份一个目录，进度实时显示<br>列出快照并浏览其中的文件<br>把一个文件恢复到另一个目录 |
| `karakeep` | [Karakeep](https://github.com/karakeep-app/karakeep) | B | 注册登录<br>保存网页链接后，后台抓取完成就显示网页标题、描述和封面图（不要求网页截图）<br>保存文字笔记和图片<br>加标签，放进列表<br>搜索结果能匹配书签标题和正文 |
| `actual-budget` | [Actual Budget](https://github.com/actualbudget/actual) | B | 首次打开设置服务器密码并登录（服务器就是应用自带的后端，不用填地址），退出后要输密码才能再进；不能选「Don't use a server」<br>新建预算、添加账户、录入交易，按分类分配预算，余额结转到下个月<br>导入 CSV 或 OFX 交易文件<br>报表（净资产、现金流）正常显示<br>文件列表里这个预算显示为已同步；关闭文件并删除本机副本，再从文件列表下载打开，账户和交易都还在 |
| `wikijs` | [Wiki.js](https://github.com/requarks/wiki) | B | 首次安装创建管理员<br>用 Markdown 编辑器新建页面并发布<br>页面树导航到新页面<br>搜索找到页面<br>查看历史并恢复旧版本 |
| `navidrome` | [Navidrome](https://github.com/navidrome/navidrome) | B | 首次创建管理员<br>扫描音乐文件夹后按专辑、艺术家浏览<br>播放一首歌并切歌<br>建播放列表并加入歌曲 |
| `beekeeper` | [Beekeeper Studio](https://github.com/beekeeper-studio/beekeeper-studio) | B | 连上示例 SQLite 库并浏览表<br>写 SQL 查询并看到结果<br>在表格里改一个值并保存<br>保存连接和查询，重开还在 |
| `node-red` | [Node-RED](https://github.com/node-red/node-red) | B | 编辑器里拖入 inject 和 debug 节点连线、部署，点 inject 在调试面板看到输出<br>加 function 节点改写消息（代码编辑器能正常输入），输出正确<br>用 http request 节点请求外网接口，调试面板显示返回内容<br>导出流程为 JSON 再导入，流程一致<br>重开应用后已部署的流程还在 |
| `linkwarden` | [Linkwarden](https://github.com/linkwarden/linkwarden) | B | 注册账号（用户名 + 密码）并登录<br>新建集合和子集合，添加书签并填写名称、描述、标签；按标签筛选、按关键字搜索都能找到它<br>上传一张本地图片和一个 PDF 作为书签：图片在列表里有预览图，两者点开都能在应用里查看<br>导入浏览器导出的书签 HTML 文件，书签按原来的文件夹出现在集合里<br>把集合共享给另一个注册用户并只给查看权限，换那个账号登录后能看到集合但不能编辑；把集合设为公开，退出登录后在应用里打开公开链接能只读浏览 |
| `calibreweb` | [Calibre-Web](https://github.com/janeczku/calibre-web) | B | 用默认管理员登录并指定书库<br>上传一本 EPUB，出现在书库里<br>在网页里阅读这本书<br>编辑书的元数据并按作者筛选 |
| `freshrss` | [FreshRSS](https://github.com/FreshRSS/FreshRSS) | B | 安装向导创建管理员（SQLite）<br>订阅测试源并抓到文章<br>标记已读、收藏，按分类筛选<br>导出 OPML |
| `zettlr` | [Zettlr](https://github.com/Zettlr/Zettlr) | B | 打开工作区目录并新建文件<br>编辑 Markdown，目录大纲随之更新<br>全文搜索工作区<br>导出为 HTML 和 DOCX |
| `kutt` | [Kutt](https://github.com/thedevs-network/kutt) | B | 首次打开创建管理员并登录<br>输入长链接生成短链接，在应用里打开这个短链接会跳到原地址<br>自定义短链后缀；给短链设密码，打开时先要求输入密码<br>在列表里查看、编辑、删除自己的短链接<br>打开过的短链在统计页显示访问次数 |
| `evershop` | [EverShop](https://github.com/evershopcommerce/evershop) | B | 安装时创建管理员<br>后台新建分类和带图片的商品<br>前台浏览商品、加入购物车、货到付款结账<br>后台看到这张订单并改状态 |
| `miniflux` | [Miniflux](https://github.com/miniflux/v2) | B | 管理员登录<br>订阅测试源并抓到文章<br>标记已读、收藏<br>建分类并把订阅放进去 |
| `kaneo` | [Kaneo](https://github.com/usekaneo/kaneo) | B | 注册登录并建工作区<br>新建项目和任务<br>看板上拖动任务改状态<br>两个窗口打开同一看板，改动实时同步 |
| `heyform` | [HeyForm](https://github.com/heyform/heyform) | B | 注册登录<br>新建一个三题的表单<br>在另一个窗口作答<br>结果页看到答卷并导出 |
| `tiddlywiki` | [TiddlyWiki](https://github.com/TiddlyWiki/TiddlyWiki5) | B | 打开应用即是服务器版维基（侧栏有同步状态图标，不是单文件版的「保存」按钮）<br>新建、编辑、删除条目（含标签）后同步状态显示已保存；应用数据目录 tiddlers/ 下对应的 .tid 文件随之新建、更新、删除<br>两个窗口：窗口 A 新建条目，窗口 B 从服务器获取更新后出现该条目<br>拖入一张图片，作为单独文件保存，关闭所有窗口重开后仍正常显示<br>按标签查看，搜索能找到条目内容 |
| `opensign` | [OpenSign](https://github.com/OpenSignLabs/OpenSign) | B | 注册登录<br>上传 PDF 并放签名域<br>另一个账号在另一个窗口签署<br>下载签好的 PDF |
| `yn` | [Yank Note](https://github.com/purocean/yn) | B | 新建笔记并编辑 Markdown，实时预览<br>新建文件夹、重命名、删除文件<br>全文搜索找到笔记<br>内置终端执行命令 |
| `rallly` | [Rallly](https://github.com/lukevella/rallly) | B | 首次打开即以本机所有者身份进入（不依赖邮件），新建日期投票并选多个候选时间<br>在另一个窗口打开分享链接，以新参与者名字投票<br>发起人看到投票汇总并选定最终时间<br>在投票下留言评论 |
| `vanblog` | [VanBlog](https://github.com/Mereithhh/vanblog) | B | 初始化管理员<br>写一篇文章并发布<br>前台看到文章，发一条评论<br>上传图片插入文章 |
| `itsaplan` | [itsaplan](https://github.com/croffasia/itsaplan) | B | 注册登录并建工作区<br>新建项目和议题<br>看板拖动议题改状态<br>新建一个周期并加入议题 |
| `excalidash` | [ExcaliDash](https://github.com/ZimengXiong/ExcaliDash) | B | 登录<br>新建、重命名白板并放进文件夹<br>画图后自动保存，重开还在<br>两个窗口打开同一张白板协同绘制 |
| `bulwark` | [Bulwark Webmail](https://github.com/bulwarkmail/webmail) | B | 用账号 A 登录收件箱<br>写一封带附件的富文本邮件发给账号 B<br>另一个窗口登录 B，收到并回复<br>按关键字搜索邮件；新建一个日历事件 |
| `homegallery` | [HomeGallery](https://github.com/xemle/home-gallery) | B | 指定照片文件夹并完成索引<br>按年份浏览时间线<br>视频有预览<br>加标签后按标签搜索 |
| `fluidcalendar` | [FluidCalendar](https://github.com/dotnetfactory/fluid-calendar) | B | 注册登录<br>新建日历事件<br>新建任务并自动排进空档<br>拖动事件改时间 |
| `tesseract` | [Tesseract](https://github.com/tesseract-ocr/tesseract) | C | 上传一张英文图片，识别出文字<br>切换到中文识别<br>复制识别结果<br>导出可搜索的 PDF |
| `ripgrep` | [ripgrep](https://github.com/BurntSushi/ripgrep) | C | 选一个目录，按关键字搜索并列出文件和行<br>用正则搜索，匹配处高亮<br>按文件类型过滤、区分大小写<br>点结果打开文件并定位到那一行 |
| `pandoc` | [Pandoc](https://github.com/jgm/pandoc) | C | 上传 Markdown 转成 DOCX 并下载<br>把 DOCX 转回 Markdown 并显示<br>转成带目录的 HTML 并预览<br>把几个 Markdown 合成一本 EPUB |
| `umami` | [Umami](https://github.com/umami-software/umami) | C | 用默认管理员登录<br>添加网站并拿到跟踪脚本<br>打开嵌了脚本的测试页，实时面板出现这次访问<br>按时间、页面、来源筛选报表 |
| `jq` | [jq](https://github.com/jqlang/jq) | C | 粘贴或打开一份 JSON<br>输入过滤表达式，结果实时显示<br>表达式写错时显示错误信息<br>保存常用表达式，重开后还在 |
| `age` | [age](https://github.com/FiloSottile/age) | C | 生成一对密钥并保存<br>用公钥加密文件，用私钥解密后内容一致<br>用口令加密和解密<br>口令错误时提示失败 |
| `convertx` | [ConvertX](https://github.com/C4illin/ConvertX) | C | 注册登录<br>PNG 转 WebP（vips 或 ffmpeg）并下载结果<br>Markdown 转 DOCX（pandoc）<br>MP4 转 MP3（ffmpeg）<br>历史记录里看到转换过的文件并能重新下载 |
| `gotify` | [Gotify](https://github.com/gotify/server) | C | 管理员登录<br>新建应用拿到令牌<br>用令牌调用接口发消息，页面实时出现<br>删除消息、删除应用 |
| `termix` | [Termix](https://github.com/Termix-SSH/Termix) | C | 创建管理员并登录<br>添加一台主机（本机 sshd）<br>打开终端执行命令<br>在文件管理里上传、下载一个文件 |
| `mealie` | [Mealie](https://github.com/mealie-recipes/mealie) | C | 用默认管理员登录<br>手动新建菜谱（食材、步骤、图片）<br>把菜谱排进本周膳食计划<br>由计划生成购物清单并勾选 |
| `ghostfolio` | [Ghostfolio](https://github.com/ghostfolio/ghostfolio) | C | 点 Get started 生成安全令牌，退出后用令牌重新登录；第一个用户自动成为管理员<br>新建账户，添加买入、卖出交易（股票、ETF）<br>总览显示持仓、市值和收益<br>导出 JSON 后删除一条交易，再导入恢复<br>分析页图表正常显示 |
| `browserquest` | [BrowserQuest](https://github.com/mozilla/BrowserQuest) | C | 输入名字进入地图，点击移动角色<br>打怪或开宝箱拿到装备，装备后外观变化<br>两个窗口用不同名字进入同一世界，能看见对方走动<br>聊天消息两边都收到<br>角色死亡后能复活继续 |
| `flame` | [Flame](https://github.com/pawelmalak/flame) | C | 新增、编辑、删除应用<br>新建书签分类并添加书签<br>搜索栏输入关键字过滤应用和书签<br>关掉应用再打开，数据和主题设置都还在 |
| `thelounge` | [The Lounge](https://github.com/thelounge/thelounge) | C | 添加 IRC 网络（如 Libera.Chat）并连接成功<br>加入频道，收发消息<br>关掉所有窗口再打开，之前加入的网络和频道自动重连，刚才的聊天记录还在<br>在应用里再添加一个连到同一网络的连接（换一个昵称），两个昵称互发私聊能收到<br>改设置（如主题）后保存生效 |
| `gdu` | [gdu](https://github.com/dundee/gdu) | C | 选一个目录扫描，按大小列出子目录和文件<br>逐层点进子目录<br>用图表显示占用比例<br>删除一个文件后占用更新 |
| `send` | [Send](https://github.com/timvisee/send) | C | 选文件上传，得到分享链接<br>应用内提供打开分享链接的入口，在另一个窗口打开链接下载，文件内容和原文件一致<br>设下载次数为 1，下载一次后链接失效；过期时间设 5 分钟，到期后失效<br>给分享加密码，不输密码打不开 |
| `cronicle` | [Cronicle](https://github.com/jhuckaby/Cronicle) | C | 用默认管理员登录<br>新建一个 Shell 插件任务，设为每分钟运行<br>立即运行任务，实时看到日志<br>在历史里看到运行记录；暂停后不再自动运行 |
| `qpdf` | [qpdf](https://github.com/qpdf/qpdf) | C | 合并两个 PDF 并下载<br>按页码范围拆分<br>旋转指定页<br>加密码保护后再解除 |
| `exiftool` | [ExifTool](https://github.com/exiftool/exiftool) | C | 打开一张照片，按分组列出全部元数据<br>修改拍摄时间并保存<br>删除 GPS 信息<br>批量处理一个目录里的照片 |
| `logio` | [log.io](https://github.com/NarrativeScience-old/log.io) | C | 往被监视的日志文件追加一行，页面实时出现<br>按流和来源筛选<br>开两个面板并排看不同的流 |
| `zipline` | [Zipline](https://github.com/diced/zipline) | C | 首次创建管理员并登录后台<br>网页上传文件和图片，得到访问链接并能打开<br>创建短链接，在应用内打开短链接能跳到原地址<br>文件列表里搜索、删除文件，查看统计<br>新建文件夹整理文件 |
| `ethercalc` | [EtherCalc](https://github.com/audreyt/ethercalc) | C | 新建表格，输入数字和公式并得到正确结果<br>两个窗口打开同一张表，一边的修改另一边实时看到<br>关掉应用再打开，表格内容还在<br>导出 CSV |
| `voidauth` | [VoidAuth](https://github.com/voidauth/voidauth) | C | 首次启动创建管理员<br>新建一个 OIDC 客户端<br>测试页发起登录，授权后拿到用户信息<br>新建用户并加入组 |
| `nightscout` | [Nightscout](https://github.com/nightscout/cgm-remote-monitor) | C | 首次配置<br>用接口写入几条模拟血糖数据<br>曲线实时更新<br>报表页看到这段数据 |
| `chibisafe` | [chibisafe](https://github.com/chibisafe/chibisafe) | C | 创建管理员并登录<br>上传图片和视频，生成缩略图<br>得到访问链接并在应用里打开<br>新建相册整理文件，加标签后能搜到 |
| `yuvomi` | [Yuvomi](https://github.com/ulsklyc/yuvomi) | C | 建家庭并直接创建一个成员账号<br>新建任务和购物清单<br>在共享日历里加事件<br>用另一个成员登录能看到同样的内容 |
| `mstream` | [mStream](https://github.com/IrosTheBeggar/mStream) | C | 指定音乐文件夹并完成扫描<br>按专辑、艺术家浏览<br>播放一首 MP3、切到下一首<br>新建播放列表并加入歌曲，重开后还在 |
| `palmr` | [Palmr](https://github.com/kyantech/Palmr) | C | 首次创建管理员<br>上传文件并建分享，设密码和到期时间<br>在应用里打开分享链接，输入密码后下载<br>建反向分享收到一个文件 |
| `pigallery2` | [PiGallery 2](https://github.com/bpatrik/pigallery2) | C | 用默认管理员登录，图库目录指向应用自带的示例照片（或设置里指定的目录），扫描后按文件夹浏览缩略图<br>打开大图，左右切换，查看 EXIF 信息<br>按文件名、日期搜索照片<br>生成分享链接，退出登录后在应用里打开能查看 |
| `traduora` | [Traduora](https://github.com/ever-co/ever-traduora) | C | 注册登录<br>新建项目并添加两种语言<br>导入一份 JSON 词条并翻译<br>导出为另一种格式 |
| `dddforum` | [DDD Forum](https://github.com/stemmlerjs/ddd-forum) | C | 注册登录<br>发帖并评论<br>投票后帖子排序变化<br>查看个人主页 |
| `talivia` | [Talivia](https://github.com/talivia-group/talivia) | C | 注册登录<br>添加网站，测试页上报访问<br>用手动收款接口（Manual Payment API）录入一笔收入<br>报表里看到收入归因到来源 |
| `transferzip` | [transfer.zip](https://github.com/robinkarlberg/transfer.zip-web) | C | 注册登录<br>上传文件得到下载链接<br>在应用里打开链接下载<br>发起一个传输请求，在另一个窗口按请求上传后能下载到 |
| `timeoff` | [TimeOff.Management](https://github.com/timeoff-management/timeoff-management-application) | C | 注册公司并成为管理员<br>添加部门和员工<br>员工提交请假，经理批准后日历上显示<br>查看员工的剩余假期 |
| `nextchat` | [NextChat](https://github.com/ChatGPTNextWeb/NextChat) | C | 在设置里填接口地址和密钥<br>发消息，回复逐字流式出现<br>新建、重命名、删除会话，重开后会话还在<br>导出一段对话 |
| `glance` | [Glance](https://github.com/glanceapp/glance) | C | 打开显示默认面板<br>在应用里改配置加一个 RSS 部件，保存后面板出现它<br>加一组书签部件<br>多个页面之间切换 |
| `pairdrop` | [PairDrop](https://github.com/schlagmichdoch/PairDrop) | C | 两个窗口互相出现在设备列表里<br>窗口 A 发一个文件，窗口 B 收到且内容一致<br>发一段文字消息，对方收到<br>改设备显示名，对方列表里随之变化 |
| `linkding` | [linkding](https://github.com/sissbruecker/linkding) | C | 创建管理员并登录<br>添加带标签的书签<br>按标签和关键字搜索<br>归档一个书签后它从列表移到归档 |
| `blinko` | [Blinko](https://github.com/blinkospace/blinko) | C | 注册登录<br>记一条带 #标签 的笔记<br>给笔记附一张图片<br>按标签和关键字筛选<br>归档一条笔记后它出现在归档列表 |
| `fluentreader` | [Fluent Reader](https://github.com/yang991178/fluent-reader) | C | 订阅测试源并显示文章<br>分组管理订阅<br>标记已读、收藏<br>搜索文章 |
| `idurar` | [IDURAR](https://github.com/idurar/idurar-erp-crm) | C | 管理员登录<br>新建客户和报价<br>新建一张发票并登记收款<br>下载发票 PDF |
| `xiaojusurvey` | [XIAOJUSURVEY](https://github.com/didi/xiaoju-survey) | C | 注册登录<br>新建问卷，加多种题型和跳转逻辑<br>发布后在另一个窗口作答<br>统计页看到答卷 |
| `tileserver` | [TileServer GL](https://github.com/maptiler/tileserver-gl) | C | 加载随包的 MBTiles 样例<br>在页面里浏览矢量地图并缩放<br>请求一张栅格瓦片 PNG 并显示<br>切换到另一个样式 |
| `whitebophir` | [WBO whiteboard](https://github.com/lovasoa/whitebophir) | C | 画笔、直线、矩形、文字工具都能画<br>橡皮擦可用<br>两个窗口打开同名白板，一边画另一边实时出现<br>画完等两三秒再关，重开后白板内容还在<br>把白板下载为 SVG 图片 |
| `bytestash` | [ByteStash](https://github.com/jordan-dalby/ByteStash) | C | 注册第一个账号并登录<br>新建片段：标题、描述、多个代码文件，语法高亮正确<br>编辑、删除片段，重开应用后数据还在<br>按分类筛选、按关键字搜索<br>生成分享链接；退出登录后在应用里打开该链接，能只读查看且不能编辑 |
| `portracker` | [Portracker](https://github.com/mostafa-wahied/portracker) | C | 打开即列出本机监听的端口和对应服务<br>启动一个新服务后刷新，列表里出现它的端口<br>输入关键字实时过滤<br>在列表、网格、表格三种视图之间切换，切换深浅色 |
| `matterwiki` | [Matterwiki](https://github.com/Matterwiki/Matterwiki) | C | 首次启动创建管理员<br>新建主题并在其中写文章<br>编辑文章后能查看历史版本<br>搜索找到文章 |
| `cloudcmd` | [Cloud Commander](https://github.com/coderaiser/cloudcmd) | C | 双栏浏览目录，进入子目录、返回上级<br>新建文件和文件夹、重命名、删除<br>在两栏之间复制、移动文件<br>用内置编辑器打开文本文件，修改后保存<br>把本机文件上传到当前目录 |
| `accountill` | [Accountill](https://github.com/panshak/accountill) | C | 注册登录<br>新建客户和发票<br>登记一笔收款，发票状态变化<br>仪表盘显示收入 |
| `jobsync` | [JobSync](https://github.com/Gsync/jobsync) | C | 注册登录<br>记录一条投递（公司、岗位）<br>改申请状态并安排面试<br>统计面板随之变化 |
| `snippetbox` | [Snippet Box](https://github.com/pawelmalak/snippet-box) | C | 新建带语言和标签的片段，代码高亮显示<br>按标签筛选、按关键字搜索<br>置顶片段显示在首页<br>编辑、删除片段，重开后改动还在 |
| `jingo` | [Jingo](https://github.com/claudioc/jingo) | C | 新建页面并保存<br>编辑后查看历史和两个版本的差异<br>恢复到旧版本<br>搜索找到页面 |
| `homepage` | [Homepage](https://github.com/gethomepage/homepage) | C | 按 services.yaml 显示服务分组和卡片<br>书签（bookmarks.yaml）显示并能点开<br>搜索小组件输入关键字出现联想建议（由后端代理）<br>服务卡片显示 siteMonitor 响应时间（不验 ping）<br>resources 小组件显示本机 CPU、内存、磁盘 |
| `dashy` | [Dashy](https://github.com/lissy93/dashy) | C | 按配置显示分组和应用磁贴，点击能打开链接<br>在界面里增删磁贴并选「保存到磁盘」（写回 conf.yml）；在设置里清掉本地改动后刷新，改动仍在<br>状态检查：磁贴显示在线或离线（走后端，不验 ping）<br>系统信息小组件显示主机内存、运行时长（来自后端）<br>切换主题；搜索栏能过滤磁贴 |
| `linuxdash` | [linux-dash](https://github.com/tariqbuilds/linux-dash) | C | 打开显示 CPU、内存、磁盘、进程<br>数值定时刷新<br>切换系统、网络、应用等分组 |
| `invoify` | [Invoify](https://github.com/al1abb/invoify) | C | 填写发票信息和条目，金额自动合计<br>实时预览发票<br>生成并下载 PDF<br>保存发票，重开后从已保存列表载入；导出 JSON |
| `wetty` | [WeTTY](https://github.com/butlerx/wetty) | C | 打开即得到一个 shell 提示符<br>执行 ls、echo 等命令并看到输出<br>改变窗口大小后终端行列随之调整<br>运行 top 这类全屏程序能正常显示和退出 |
| `ackee` | [Ackee](https://github.com/electerious/Ackee) | C | 登录<br>添加域名，拿到跟踪脚本<br>测试页访问后报表里出现<br>切换按日、按月的视图 |
| `dashdot` | [dashdot](https://github.com/MauriceNino/dashdot) | C | 打开即显示 CPU、内存、磁盘、网络部件<br>数值随后端推送实时变化<br>显示本机的操作系统、主机名和运行时间<br>在应用里改配置只留 CPU 和内存两个部件，重开后生效（对应配置项 DASHDOT_WIDGET_LIST） |
| `agar-io-clone` | [Agar.io clone](https://github.com/owenashurst/agar.io-clone) | C | 输入昵称进入游戏，鼠标控制细胞移动<br>吃到地图上的食物后细胞变大，排行榜实时更新<br>开两个窗口进同一局，互相看得见；体积明显大的一方能吞掉小的一方<br>分裂（空格）和喷射质量（W）可用<br>游戏内聊天：一个窗口发的消息另一个窗口收到 |
| `raneto` | [Raneto](https://github.com/ryanlelek/Raneto) | C | 首页按目录列出文章，点开 Markdown 渲染正常<br>全文搜索能搜到文章正文里的词<br>用应用说明里给出的账号登录后，在线新建、编辑、删除文章，改动写回文件<br>新建分类（目录），导航里出现 |
| `chronoframe` | [ChronoFrame](https://github.com/HoshinoSuzumi/chronoframe) | C | 创建管理员并登录后台<br>上传照片，生成缩略图并显示 EXIF<br>按时间浏览<br>新建相册并加入照片 |
| `psitransfer` | [PsiTransfer](https://github.com/psi-4ward/psitransfer) | C | 选多个文件上传，显示进度，完成后得到下载链接<br>在应用里打开下载链接，能下载单个文件，也能打包下载 zip<br>设置下载密码，不输密码不能下载<br>设为一次性下载，下载一次后再打开链接提示已失效 |
| `drift` | [Drift](https://github.com/MaxLeiter/Drift) | C | 注册登录<br>新建包含两个文件的片段<br>设为私有、公开或密码保护<br>在应用里打开分享链接查看 |
| `dumbassets` | [DumbAssets](https://github.com/DumbWareio/DumbAssets) | C | 输入 PIN 进入<br>新建资产并添加子组件<br>上传照片和票据<br>按名称、型号、序列号搜索，给资产加标签并按标签筛选 |
| `razzia` | [Razzia](https://github.com/Ralex91/Razzia) | C | 管理端新建一套题<br>开一局，得到房间码<br>另外两个窗口用房间码加入<br>答题后排行榜实时更新 |
| `tasks-md` | [Tasks.md](https://github.com/BaldissaraMatheus/Tasks.md) | C | 新建、重命名、删除看板列<br>新建卡片并拖到别的列，重开应用后位置不丢<br>卡片内容保存为应用数据目录下对应列文件夹里的 .md 文件<br>给卡片加标签，并按标签筛选 |
| `deer-flow` | [DeerFlow](https://github.com/bytedance/deer-flow) | A | 注册本地账号并登录<br>新建对话，提一个要联网查资料的问题，得到带来源链接的研究报告<br>让它写一段 Python 代码并在沙箱里运行，对话里看到运行结果和生成的文件<br>上传一个 PDF 或 CSV，让它总结或分析内容<br>关掉应用再打开，对话历史还在，能接着上次的对话继续问 |
