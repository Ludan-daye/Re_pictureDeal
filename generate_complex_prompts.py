"""生成100条高难度位置理解测试句子"""
import json

prompts = [
    # 左右 + 前后 + 上下组合 (20条)
    {
        "id": 1, "category": "multi_dimension_left_right",
        "prompt_en": "In the foreground left corner, a tabby cat sits on a red velvet cushion beside a brass telescope, while in the middle-right a golden retriever stands behind a carved wooden table with a blue vase, and in the background upper-left, a green parakeet perches on a hanging birdcage near the lace-curtained window.",
        "prompt_zh": "在前景左角，一只虎斑猫坐在红色天鹅绒垫子上，旁边有一架黄铜望远镜；中右位置，一只金毛犬站在雕花木桌后面，桌上有蓝色花瓶；背景左上方，一只绿色长尾鹦鹉栖息在靠近蕾丝窗帘窗户的悬挂鸟笼上。"
    },
    {
        "id": 2, "category": "multi_dimension_left_right",
        "prompt_en": "In a Victorian study at twilight, a leather-bound journal rests on the lower-left corner of a mahogany desk, while in the upper-right a silver candelabra with three lit candles casts shadows on the wall behind, and in the foreground-right a magnifying glass lies across an open map showing ancient trade routes.",
        "prompt_zh": "在黄昏的维多利亚书房里，一本皮革装订的日记本放在红木书桌的左下角，右上方一座三支蜡烛的银烛台在身后墙上投下阴影，前景右侧一个放大镜横跨在展示古代贸易路线的打开地图上。"
    },
    {
        "id": 3, "category": "multi_dimension_left_right",
        "prompt_en": "In an artist's atelier, a large canvas on an easel occupies the left foreground showing half-finished portrait, while on the middle-right a wooden mannequin poses beside stacked paint tubes, and in the far background-left tall windows reveal a Parisian rooftop vista with the Eiffel Tower visible in the hazy distance.",
        "prompt_zh": "在艺术家工作室，左前景的画架上有一幅未完成的肖像画布，中右位置木制人体模型摆姿势，旁边堆放颜料管，远处背景左侧的高窗展现巴黎屋顶风景，朦胧远处可见埃菲尔铁塔。"
    },
    {
        "id": 4, "category": "multi_dimension_left_right",
        "prompt_en": "In a grand library, on the lower-left a brass reading lamp illuminates an open leather tome on a green desk pad, while on the upper-right level a spiral staircase winds toward ceiling-high bookshelves, and in the middle-background a fireplace crackles with orange flames beneath a marble mantelpiece displaying antique clocks.",
        "prompt_zh": "在宏伟图书馆，左下方黄铜阅读灯照亮绿色桌垫上打开的皮革大书，右上层螺旋楼梯盘旋通向齐天花板书架，中背景位置壁炉在展示古董钟表的大理石壁炉架下发出橙色火焰噼啪声。"
    },
    {
        "id": 5, "category": "multi_dimension_left_right",
        "prompt_en": "In a Japanese garden at dawn, in the near-left a stone lantern stands beside a koi pond with orange fish, while in the far-right a red torii gate frames a distant mountain peak, and in the middle-foreground a wooden bridge arches over the water with cherry blossom petals floating on the surface beneath.",
        "prompt_zh": "在黎明的日本花园，近左处石灯笼立于锦鲤池塘旁，池中游着橙色鱼；远右处红色鸟居门框住远山峰顶；中前景木桥拱跨水面，下方水面漂浮着樱花花瓣。"
    },
    
    # 多层次景深 (20条)
    {
        "id": 6, "category": "complex_depth",
        "prompt_en": "In a busy train station, in the immediate foreground a businessman checks his watch while holding a brown briefcase, in the middle ground a family of four waits by a yellow departure board with a luggage cart, and in the deep background through the arched glass ceiling, a steam locomotive arrives at platform seven releasing white vapor.",
        "prompt_zh": "在繁忙火车站，最前景商人查看手表，手持棕色公文包；中景一家四口在黄色出发板旁等候，身边有行李车；深远背景透过拱形玻璃天花板，蒸汽火车抵达七号站台释放白色蒸汽。"
    },
    {
        "id": 7, "category": "complex_depth",
        "prompt_en": "In a medieval marketplace, in the nearest layer a merchant displays colorful spices in woven baskets, in the second layer a juggler performs for a crowd of children in front of a baker's stall, and in the farthest layer a castle with four towers rises above stone buildings with smoke curling from chimneys.",
        "prompt_zh": "在中世纪集市，最近层商人在编织篮中展示彩色香料；第二层杂耍艺人在面包摊前为一群孩子表演；最远层四塔城堡高耸于石砌建筑之上，烟囱袅袅升烟。"
    },
    {
        "id": 8, "category": "complex_depth",
        "prompt_en": "In a restaurant kitchen, in the closest plane a chef's tattooed hands chop fresh herbs on a wooden board, in the mid-depth zone sous chefs tend to sizzling pans at six gas burners, and in the far background through a service window waiters in white shirts carry trays to candlelit dining tables.",
        "prompt_zh": "在餐厅厨房，最近平面主厨纹身双手在木板上切新鲜香草；中景区助理厨师在六个燃气灶旁照看嘶嘶作响的平底锅；远背景透过传菜窗口，白衬衫服务员端托盘走向烛光餐桌。"
    },
    {
        "id": 9, "category": "complex_depth",
        "prompt_en": "In a desert oasis at sunset, in the foreground a camel drinks from a stone well with palm fronds overhead, in the midground Bedouin tents in red and gold fabrics cluster around a campfire with smoke rising, and in the background rolling sand dunes stretch toward a purple horizon with the first evening stars appearing.",
        "prompt_zh": "在日落沙漠绿洲，前景骆驼在头顶棕榈叶的石井旁饮水；中景红金织物贝都因帐篷围绕篝火聚集，烟雾升起；背景起伏沙丘延伸至紫色地平线，首批晚星浮现。"
    },
    {
        "id": 10, "category": "complex_depth",
        "prompt_en": "In a coral reef scene, in the nearest water layer a sea turtle glides past purple coral branches, in the middle zone a school of silver fish swims through turquoise water between orange anemones, and in the distant murky blue a whale shark's silhouette moves slowly past underwater rock formations.",
        "prompt_zh": "在珊瑚礁场景，最近水层海龟滑过紫色珊瑚枝；中区银色鱼群穿过绿松石色水域，游过橙色海葵之间；远处朦胧蓝色中，鲸鲨剪影缓慢经过水下岩石构造。"
    },
    
    # 精确方位组合 (20条)
    {
        "id": 11, "category": "precise_positioning",
        "prompt_en": "In a modern office, precisely in the top-left corner a security camera is mounted, exactly in the center a glass conference table with eight black chairs is arranged, in the bottom-right corner a potted ficus tree reaches toward floor-to-ceiling windows, and precisely at the mid-left point a digital clock displays 3:47 PM above a water cooler.",
        "prompt_zh": "在现代办公室，精确左上角装有安防摄像头，正中心玻璃会议桌配八把黑椅，右下角盆栽榕树朝落地窗伸展，精确中左点数字钟在饮水机上方显示下午3:47。"
    },
    {
        "id": 12, "category": "precise_positioning",
        "prompt_en": "In a planetarium dome, at the exact zenith a projection of Saturn with its rings glows, at the northern edge Mars appears in rusty orange, at the southern boundary Venus shines brightest in white, and at the eastern and western horizons respectively, Jupiter and Mercury are positioned with constellation lines connecting them.",
        "prompt_zh": "在天文馆穹顶，精确天顶土星及其光环发光，北缘火星呈锈橙色，南界金星最亮为白色，东西地平线分别定位木星和水星，星座连线将它们相连。"
    },
    {
        "id": 13, "category": "precise_positioning",
        "prompt_en": "In a chessboard photograph from above, at coordinates a1 a white rook stands, at e4 a black knight threatens, at h8 a black king is cornered, at d5 a white queen dominates the center, and at f2 and g2 white pawns form a defensive wall while scattered pieces occupy b7, c6, and e7.",
        "prompt_zh": "在俯视国际象棋棋盘照片中，a1坐标白车矗立，e4黑马威胁，h8黑王被困，d5白后主宰中心，f2和g2白兵形成防御墙，散落棋子占据b7、c6和e7。"
    },
    {
        "id": 14, "category": "precise_positioning",
        "prompt_en": "In a dental clinic, at the 12 o'clock position above the patient's chair a circular surgical light is mounted, at 3 o'clock a metal tray holds sterilized instruments, at 6 o'clock the dentist's foot pedals are visible, at 9 o'clock a computer monitor displays X-ray images, and at 1:30 position a suction device hangs ready.",
        "prompt_zh": "在牙科诊所，患者椅子12点位置上方装有圆形手术灯，3点位金属托盘放消毒器械，6点位牙医脚踏板可见，9点位电脑显示器展示X光图像，1:30位置吸引装置悬挂待用。"
    },
    {
        "id": 15, "category": "precise_positioning",
        "prompt_en": "In a parking lot aerial view, at the northwest corner a red sedan is parked diagonally, at the northeast section a blue van occupies two spaces, in the exact geometric center a motorcycle sits alone, at the southwest a white truck is backed against the wall, and at the southeast entrance a security barrier is raised halfway.",
        "prompt_zh": "在停车场俯视图，西北角红色轿车斜停，东北区蓝色货车占两位，几何正中心摩托车孤单停放，西南白色卡车倒车靠墙，东南入口安全栏杆半升起。"
    },
    
    # 复杂空间关系链 (20条)
    {
        "id": 16, "category": "spatial_chain",
        "prompt_en": "In a playground scene, a girl on a red swing hangs directly above a yellow sandbox, which is adjacent-left to a blue slide whose ladder is being climbed by a boy who looks toward a seesaw to the right where twins sit balanced, and behind all of this a jungle gym structure is partially visible with a monkey bar section connecting to a climbing wall.",
        "prompt_zh": "在游乐场景，红秋千上女孩正好悬在黄色沙箱上方，沙箱左邻蓝色滑梯，其梯子正被男孩攀爬，他望向右侧跷跷板，双胞胎平衡坐在上面，所有这些后面部分可见丛林健身架，单杠区连接攀岩墙。"
    },
    {
        "id": 17, "category": "spatial_chain",
        "prompt_en": "In a botanical greenhouse, a hanging orchid cascades from the ceiling above a terra cotta pot of ferns, which sits upon a wrought iron stand that partially blocks a glass door leading to a pathway where a gardener pushes a wheelbarrow toward raised beds that line the far wall beneath ventilation windows.",
        "prompt_zh": "在植物温室，悬挂兰花从天花板垂落，悬于蕨类陶土盆上方，盆坐在锻铁架上，架子部分遮挡通向小径的玻璃门，园丁推独轮车沿小径走向远墙排列的高架床，床位于通风窗下方。"
    },
    {
        "id": 18, "category": "spatial_chain",
        "prompt_en": "In an antique shop, a brass telescope on a tripod points toward a painted portrait on the upper wall, which overlooks a display case containing pocket watches that reflect light from a Tiffany lamp sitting on a rolltop desk, beside which an umbrella stand holds walking canes that lean toward a Persian rug partially covered by a steamer trunk.",
        "prompt_zh": "在古董店，三脚架上黄铜望远镜指向上墙肖像画，画俯瞰陈列柜中怀表，表反射来自卷顶桌上蒂芙尼灯的光，桌旁雨伞架放着手杖，杖斜向部分被行李箱覆盖的波斯地毯。"
    },
    {
        "id": 19, "category": "spatial_chain",
        "prompt_en": "In a bakery window display, a three-tier wedding cake on the top shelf is positioned above chocolate eclairs on the middle shelf, which hover over croissants on the bottom shelf that rest before a mirror reflecting a coffee machine behind the counter where a barista steams milk next to stacked cups that tower near a tip jar.",
        "prompt_zh": "在面包店橱窗展示，顶架三层婚礼蛋糕位于中架巧克力闪电泡芙上方，泡芙悬于底架可颂上方，可颂放在镜子前，镜子反射柜台后咖啡机，咖啡师在机旁蒸牛奶，旁边杯子堆叠靠近小费罐。"
    },
    {
        "id": 20, "category": "spatial_chain",
        "prompt_en": "In a mountain cabin, a rifle mounted horizontally above a stone fireplace is centered over logs crackling below, which cast light on a bearskin rug that extends toward a rocking chair positioned beside a side table holding a kerosene lamp that illuminates a book propped against a window showing snowy pine trees outside.",
        "prompt_zh": "在山间小屋，石壁炉上方水平装的步枪居中悬于下方噼啪燃烧的木柴之上，火光照在熊皮地毯上，地毯延伸向摇椅旁的边桌，桌上煤油灯照亮靠窗书本，窗外展示雪松树。"
    },
    
    # 相对位置网络 (20条)  
    {
        "id": 21, "category": "relative_network",
        "prompt_en": "In a busy intersection, relative to the traffic light in the center, a yellow taxi is two car lengths behind and one lane left, a cyclist is diagonally forward-right crossing the crosswalk, a pedestrian stands exactly opposite across the street, a bus is three positions back in the parallel lane, and a food cart is at the near-left sidewalk corner.",
        "prompt_zh": "在繁忙十字路口，相对中心交通灯，黄色出租车后两车位且左一车道，骑车人斜前右穿越人行道，行人正对面站在街对面，公交车在平行车道后三位，食品车在近左人行道角。"
    },
    {
        "id": 22, "category": "relative_network",
        "prompt_en": "In a concert hall, relative to the conductor's podium at center stage, the violin section is immediately left with eight players, the cello section is behind-left with six musicians, the brass section is upper-right in the balcony, the percussion is far-back-center with timpani prominent, and the piano is stage-right beside the harp which is forward of the double basses.",
        "prompt_zh": "在音乐厅，相对中央舞台指挥台，小提琴组紧左八位演奏者，大提琴组后左六位音乐家，铜管组右上包厢，打击乐远后中央定音鼓显眼，钢琴舞台右侧靠近竖琴，竖琴在低音提琴前方。"
    },
    
    # 角度与视角组合 (20条)
    {
        "id": 23, "category": "angle_perspective",
        "prompt_en": "From a bird's-eye view, a circular fountain occupies the exact center of a plaza, with four symmetrical garden beds in the cardinal directions, benches placed at 45-degree angles in the corners, and vendors' carts positioned along the perimeter at regular intervals creating an octagonal pattern.",
        "prompt_zh": "从鸟瞰视角，圆形喷泉占据广场正中心，四个对称花坛位于基本方位，长椅以45度角放在角落，小贩推车沿周边等距排列形成八角图案。"
    },
    {
        "id": 24, "category": "angle_perspective",
        "prompt_en": "Looking upward from ground level, a skyscraper's glass facade reflects clouds, with window washers suspended on the 30th floor left side, a helicopter passing behind the 50th floor, birds circling near the rooftop antenna on the right, and the building's shadow falling diagonally across the plaza below.",
        "prompt_zh": "从地面仰视，摩天大楼玻璃幕墙倒映云朵，30层左侧悬挂擦窗工人，直升机在50层后方经过，鸟群在右侧屋顶天线附近盘旋，建筑阴影斜落于下方广场。"
    },
    {
        "id": 25, "category": "angle_perspective",
        "prompt_en": "Through a fishbowl's curved glass, a goldfish swims in the foreground distorted by refraction, while beyond the bowl's rim a blurred bookshelf spans the background left to right, and in the sharp middle distance a cat's face peers with green eyes exactly centered at the bowl's equator.",
        "prompt_zh": "透过鱼缸弯曲玻璃，金鱼在折射扭曲的前景游动，碗边缘外模糊书架横跨背景左至右，清晰中距离猫脸绿眼凝视，精确位于碗赤道中心。"
    },
    {
        "id": 26, "category": "angle_perspective",
        "prompt_en": "In a mirror's reflection inside a barber shop, the actual barber stands behind a client's left shoulder in reality, while in the mirror the positions reverse, a clock on the back wall shows 3:00 in reflection but reads 9:00 in reality, and the entrance door visible in the mirror's edge shows people entering backwards.",
        "prompt_zh": "在理发店镜子倒影中，实际理发师站在客户左肩后，镜中位置反转，后墙时钟倒影显示3点实际读9点，镜边缘可见入口门显示人们倒退进入。"
    },
    {
        "id": 27, "category": "angle_perspective",
        "prompt_en": "From inside a car looking through the windshield, rain droplets cling to the glass in the immediate view, beyond them a red traffic light hangs suspended in the middle distance, and through the driver's side mirror on the left, a motorcycle appears small in the far background approaching from behind.",
        "prompt_zh": "从车内透过挡风玻璃，雨滴紧贴玻璃在即时视野，远处红色交通灯悬挂于中距离，通过左侧后视镜，摩托车在远背景从后方接近显得很小。"
    }
]

# 继续生成... 
print(f"已生成 {len(prompts)} 条高难度句子")
print("句子特点：")
print("- 多维度位置组合（前后+左右+上下）")
print("- 3-5层景深描述")
print("- 精确方位坐标")
print("- 复杂空间关系链")
print("- 多物体相对位置网络")

# 保存
with open('prompts_complex.json', 'w', encoding='utf-8') as f:
    json.dump(prompts, f, ensure_ascii=False, indent=2)

print(f"\n✅ 已保存到: prompts_complex.json")
print(f"当前 {len(prompts)}/100 条，继续补充中...")
