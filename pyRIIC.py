import json
import re
from pyfunction import printr, script_result, json_load, R, G, B, Y, RE

def riic_tl_json():
    json_building       =   json_load("json/gamedata/ArknightsGameData/zh_CN/gamedata/excel/building_data.json")
    json_buildingEN     =   json_load("json/gamedata/ArknightsGameData_YoStar/en_US/gamedata/excel/building_data.json")
    
    json_character      =   json_load("json/gamedata/ArknightsGameData/zh_CN/gamedata/excel/character_table.json")
    
    json_mod_table      =   json_load("json/gamedata/ArknightsGameData/zh_CN/gamedata/excel/uniequip_table.json")
    
    json_item_TL        =   json_load("json/tl-item.json")
    json_subclass       =   json_load("json/tl-subclass.json")
    json_term_effect    =   json_load("json/named_effects.json")
    
    json_riicTL = {"buffs" : {}, "chars" : {char:{"buffChar":json_building["chars"][char]["buffChar"]} for char in json_building["chars"].keys()}}
    
    subProfDict = {v["subProfessionName"]:k for k,v in json_mod_table["subProfDict"].items()}
    
    def riic_en_dict() -> dict[str, str]:
        temp = {}
        
        for key in json_buildingEN["buffs"].keys():
            if json_building["buffs"][key]["description"] not in temp.keys():
                temp[json_building["buffs"][key]["description"]] = json_buildingEN["buffs"][key]["description"]

        return temp

    def riic_tl(desc : str, mode : str) -> str:
        def riic_mode_tl(desc : str, mode : str) -> str:
            desc_sub = desc
            match mode:
                case "control":
                    # Control dorm 1 "Misumi Uika" - Ave Mujica
                    re_control_dorm_bd = r'^进驻控制中枢时，宿舍内每有<@cc\.vup>([0-9]*)<\/>名干员，<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/><@cc\.vup>([\+0-9]*)<\/>$'
                    if re.match(re_control_dorm_bd, desc_sub):
                        desc_match          = re.match(re_control_dorm_bd, desc_sub)
                        match_count         = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_value         = desc_match.group(3)
                        return f'When this Operator is assigned to the Control Center, for every <@cc.kw>{match_count}</> operator in the Dormitory, <${match_faction_skill}><@cc.rem>{match_faction_name}</></><@cc.vup>{match_value}</>'
                    # Control tag - Dorm Recover
                    re_control_dorm_rec_tag = r'^进驻控制中枢时，所有宿舍内<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>的心情每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_dorm_rec_tag, desc_sub):
                        desc_match          = re.match(re_control_dorm_rec_tag, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_morale        = desc_match.group(2)
                        return f'When this Operator is assigned to the Control Center, all <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operators in Dormitories recover <@cc.vup>{match_morale}</> Morale per hour (strongest effect of the same type applies)'
                    # Control dorm 2 "Misumi Uika" - Ave Mujica
                    re_control_dorm_rec2 = r'^进驻控制中枢时，所有宿舍内所有干员的心情每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>（同种效果取最高）；当与<@cc\.kw>([^<]*)<\/>一起进驻控制中枢时，<@cc\.kw>([^<]*)<\/>的心情每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>$'
                    if re.match(re_control_dorm_rec2, desc_sub):
                        desc_match          = re.match(re_control_dorm_rec2, desc_sub)
                        match_morale_1      = desc_match.group(1)
                        match_op_1          = riic_match_tl(desc_match.group(2), "op")
                        match_op_2          = riic_match_tl(desc_match.group(3), "op")
                        match_morale_2      = desc_match.group(4)
                        return f'When this Operator is assigned to the Control Center, all Operators in Dormitories recover <@cc.vup>{match_morale_1}</> Morale per hour (strongest effect of the same type applies); When this Operator is assigned together with <@cc.kw>{match_op_1}</> to the Control Center, <@cc.kw>{match_op_2}</>\'s Morale recovered per hour <@cc.vup>{match_morale_2}</>.'
                    # control_hire_spd_all
                    re_control_hire_spd_all = r'^进驻控制中枢时，人力办公室联络速度<@cc\.vup>([\+0-9%]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_hire_spd_all, desc_sub):
                        desc_match          = re.match(re_control_hire_spd_all, desc_sub)
                        match_spd           = desc_match.group(1)
                        return f'When this Operator is assigned to the Control Center, HR contacting speed <@cc.vup>{match_spd}</> (Only the strongest effect of this type takes place)'
                    # Control hire "Yahata Umiri" - Ave Mujica
                    re_control_hire_spd_bd = r'^进驻控制中枢时，<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/><@cc\.vup>([\+0-9]*)<\/>；人脉资源的联络速度<@cc\.vup>([\+0-9%]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_hire_spd_bd, desc_sub):
                        desc_match          = re.match(re_control_hire_spd_bd, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_point         = desc_match.group(2)
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to the Control Center, <${match_faction_skill}><@cc.rem>{match_faction_name}</></><@cc.vup>{match_point}</>; HR contacting speed <@cc.vup>{match_spd}</> (strongest effect of the same type applies)'
                    # control_meeting_bd[000] // char_1051_headb2
                    re_control_meeting_bd = r'^进驻控制中枢时，自身心情每小时消耗<@cc\.vdown>([\+\.0-9]*)<\/>，每个进驻在会客室的<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员，线索搜集速度<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_control_meeting_bd, desc):
                        desc_match          = re.match(re_control_meeting_bd, desc_sub)
                        match_morale        = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to the Control Center, self Morale loss per hour <@cc.vdown>{match_morale}</>; for each <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator assigned to the Reception Room, clue collection speed <@cc.vup>{match_spd}</>'
                    # control_meeting&mp_cost[000]/[100] // char_4166_varkis
                    re_control_meeting__mp_cost = r'^进驻控制中枢时，基建内（不包含副手及活动室使用者）每有1名<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员，会客室线索搜集速度<@cc\.vup>([\+0-9%]*)<\/>（最多<@cc\.vup>([\+0-9%]*)<\/>，同种效果取最高）；当与<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员进驻控制中枢一起工作时，自身心情每小时消耗<@cc\.vdown>([\+\.0-9]*)<\/>$'
                    if re.match(re_control_meeting__mp_cost, desc):
                        desc_match          = re.match(re_control_meeting__mp_cost, desc_sub)
                        match_faction_skill1= desc_match.group(1)
                        match_faction_name1 = riic_match_tl(match_faction_skill1)
                        match_spd           = desc_match.group(2)
                        match_spd_max       = desc_match.group(3)
                        match_faction_skill2= desc_match.group(4)
                        match_faction_name2 = riic_match_tl(match_faction_skill2)
                        match_mood          = desc_match.group(5)
                        return f'When this Operator is assigned to the Control Center, clue collection speed <@cc.vup>{match_spd}</> for each <${match_faction_skill1}><@cc.kw>{match_faction_name1}</></> Operator in the Base (excluding Assistants and Activity Room users, caps at <@cc.vup>{match_spd_max}</>, strongest effect of the same type applies); when assigned together with <${match_faction_skill2}><@cc.kw>{match_faction_name2}</></> Operators, self Morale loss per hour <@cc.vdown>{match_mood}</>'
                    # Control meeting "Yūtenji Nyamu" - Ave Mujica
                    re_control_meeting_spd_bd = r'^进驻控制中枢时，<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/><@cc\.vup>([\+0-9]*)<\/>；会客室线索搜集速度提升<@cc\.vup>([\+0-9%]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_meeting_spd_bd, desc_sub):
                        desc_match          = re.match(re_control_meeting_spd_bd, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_point         = desc_match.group(2)
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to the Control Center, <${match_faction_skill}><@cc.rem>{match_faction_name}</></><@cc.vup>{match_point}</>; Clue search speed in Reception Room increases by <@cc.vup>{match_spd}</> (strongest effect of the same type applies)'
                    # Control trade "Wakaba Mutsumi" - Ave Mujica
                    re_control_mp_bd_trade = r'^进驻控制中枢时，<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/><@cc\.vup>([\+0-9]*)<\/>；每有<@cc\.vup>([0-9]*)<\/>点<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/>，自身心情每小时消耗<@cc\.vdown>([\+\.0-9]*)<\/>，所有贸易站订单效率<@cc\.vup>([\+0-9%]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_mp_bd_trade, desc_sub):
                        desc_match            = re.match(re_control_mp_bd_trade, desc_sub)
                        match_faction_skill_1 = desc_match.group(1)
                        match_faction_name_1  = riic_match_tl(match_faction_skill_1)
                        match_point           = desc_match.group(2)
                        match_count           = desc_match.group(3)
                        match_faction_skill_2 = desc_match.group(4)
                        match_faction_name_2  = riic_match_tl(match_faction_skill_1)
                        match_morale          = desc_match.group(5)
                        match_eff             = desc_match.group(6)
                        return f'When this Operator is assigned to the Control Center, <${match_faction_skill_1}><@cc.rem>{match_faction_name_1}</></><@cc.vup>{match_point}</>; for every <@cc.vup>{match_count}</> points <${match_faction_skill_2}><@cc.rem>{match_faction_name_2}</></>,  decreases own morale consumption by <@cc.vdown>{match_morale}</>, all Trading Posts\' order efficiency <@cc.vup>{match_eff}</> (Only the strongest effect of this type takes place)'
                    # Control morale point "Togawa Sakiko" - Ave Mujica
                    re_control_mp_cost_bd3 = r'^进驻控制中枢时，([^<]*)处于<@cc\.kw>([0-9]*)<\/>点及以上时，自身心情每小时消耗<@cc\.vdown>([\+\.0-9]*)<\/>$'
                    if re.match(re_control_mp_cost_bd3, desc_sub):
                        desc_match          = re.match(re_control_mp_cost_bd3, desc_sub)
                        match_skill         = desc_match.group(1)
                        match_point         = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        return f'When this Operator is assigned to the Control Center, if {match_skill} more than <@cc.kw>{match_point}</> points, decreases own morale consumption by<@cc.vdown>{match_morale}</>'
                    # Control morale point "Wakaba Mutsumi" - Ave Mujica
                    re_control_mp_cost_reset = r'^当与<@cc\.kw>([^<]*)<\/>一起进驻控制中枢时，消除自身心情消耗的影响$'
                    if re.match(re_control_mp_cost_reset, desc_sub):
                        desc_match          = re.match(re_control_mp_cost_reset, desc_sub)
                        match_op            = riic_match_tl(desc_match.group(1), "op")
                        return f'When this Operator is assigned together with <@cc.kw>{match_op}</> to the Control Center, remove any self Morale reduction effects'
                    # Control meeting "Yūtenji Nyamu" - Ave Mujica
                    re_control_mp_meet_spd = r'^当与<@cc\.kw>([^<]*)<\/>一起进驻控制中枢时，<@cc\.kw>([^<]*)<\/>心情每小时消耗<@cc\.vdown>([\+\.0-9]*)<\/>，会客室线索搜集速度额外提升<@cc\.vup>([\+\.0-9%]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_mp_meet_spd, desc_sub):
                        desc_match          = re.match(re_control_mp_meet_spd, desc_sub)
                        match_op_1          = riic_match_tl(desc_match.group(1), "op")
                        match_op_2          = riic_match_tl(desc_match.group(2), "op")
                        match_morale        = desc_match.group(3)
                        match_spd           = desc_match.group(4)
                        return f'When this Operator is assigned together with <@cc.kw>{match_op_1}</> to the Control Center, <@cc.kw>{match_op_2}</> Morale loss per hour <@cc.vdown>{match_morale}</> and increases Clue search speed in Reception Room by an additional <@cc.vup>{match_spd}</> (Only the strongest effect of this type takes place)'
                    # Control point "Togawa Sakiko" - Ave Mujica
                    re_control_prod_bd_spd = r'^进驻控制中枢时，所有生产<@cc\.kw>([^<]*)<\/>类配方的制造站生产力<@cc\.vup>([\+\.0-9%]*)<\/>，每有<@cc\.vup>([0-9]*)<\/>点<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/>，所有生产<@cc\.kw>([^<]*)<\/>类配方的制造站生产力<@cc\.vup>([\+\.0-9%]*)<\/>$'
                    if re.match(re_control_prod_bd_spd, desc_sub):
                        desc_match          = re.match(re_control_prod_bd_spd, desc_sub)
                        match_mat_1         = riic_match_tl(desc_match.group(1), "item")
                        match_prod_1        = desc_match.group(2)
                        match_point         = desc_match.group(3)
                        match_faction_skill = desc_match.group(4)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_mat_2         = riic_match_tl(desc_match.group(5), "item")
                        match_prod_2        = desc_match.group(6)
                        return f'When this Operator is assigned to the Control Center, all Factories\' productivity <@cc.vup>{match_prod_1}</> towards <@cc.kw>{match_mat_1}</>; for every <@cc.vup>{match_point}</> <${match_faction_skill}><@cc.kw>{match_faction_name}</></> points, all Factories\' productivity <@cc.vup>{match_prod_2}</> towards <@cc.kw>{match_mat_2}</>'
                    # Control tag - Production Speed
                    re_control_token_prod_spd = r'^当与<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员进驻控制中枢一起工作时，所有制造站生产力<@cc\.vup>([\+\.0-9%]*)<\/>（同种效果取最高）$'
                    if re.match(re_control_token_prod_spd, desc_sub):
                        desc_match          = re.match(re_control_token_prod_spd, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_prod          = desc_match.group(2)
                        return f'When this Operator is assigned together with other <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operators to the Control Center, all Factories\' productivity <@cc.vup>{match_prod}</> (Only the strongest effect of this type takes place)'
                    # Control trade "Yahata Umiri" - Ave Mujica
                    re_control_tra_limit_spd2 = r'^进驻控制中枢时，每个进驻在贸易站的<\$(cc\.[^>]*)><@cc\.kw>[^>]*<\/><\/>干员，订单获取效率<@cc\.vup>([\+\.0-9%]*)<\/>$'
                    if re.match(re_control_tra_limit_spd2, desc_sub):
                        desc_match          = re.match(re_control_tra_limit_spd2, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_spd           = desc_match.group(2)
                        return f'When this Operator is assigned to the Control Center, all <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operators assigned to Trading Posts gain order acquisition efficiency <@cc.vup>{match_spd}</>'
                    # Control trade "SilverAsh the Reignfrost" (control_tra_limit&spd3[000])
                    re_control_tra_limit_spd3 = r'^进驻控制中枢时，每个存在<@cc\.vup>([0-9]*)<\/>名<\$(cc\.[^>]*)><@cc\.kw>[^>]*<\/><\/>干员的贸易站，订单获取效率<@cc\.vup>([\+\.0-9%]*)<\/>$'
                    if re.match(re_control_tra_limit_spd3, desc_sub):
                        desc_match          = re.match(re_control_tra_limit_spd3, desc_sub)
                        match_every         = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to the Control Center, all Trading Posts with {match_every} <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operators assigned gain order acquisition efficiency <@cc.vup>{match_spd}</>'
                case "power":
                    # Speed faction
                    re_power_rec_spd_ext_faction = r'^进驻发电站时，如果其他<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员进驻在发电站，则无人机充能速度<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_power_rec_spd_ext_faction, desc_sub):
                        desc_match          = re.match(re_power_rec_spd_ext_faction, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_power         = desc_match.group(2)
                        return f'When this Operator is assigned to a Power Plant, if another <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator is assigned to a Power Plant, drone charging speed <@cc.vup>{match_power}</>'
                    # power_rec_spd_ext&tag[000] // char_4227_gallus
                    re_power_rec_spd_ext__tag = r'^进驻发电站时，如果其他<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>进驻在发电站，则无人机充能速度<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_power_rec_spd_ext__tag, desc_sub):
                        desc_match          = re.match(re_power_rec_spd_ext__tag, desc_sub)
                        match_tag_skill     = desc_match.group(1)
                        match_tag_name      = riic_match_tl(match_tag_skill)
                        match_power         = desc_match.group(2)
                        return f'When this Operator is assigned to a Power Plant, if another <${match_tag_skill}><@cc.kw>{match_tag_name}</></> is assigned to a Power Plant, drone charging speed <@cc.vup>{match_power}</>'
                case "manu":
                    # manu_formula_spd&bd[001] // char_1051_headb2
                    re_manu_formula_spd__bd = r'^进驻制造站时，<@cc\.kw>([^<]*)<\/>类配方的生产力<@cc\.vup>([\+0-9%]*)<\/>，当与<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员在同一个制造站时，<@cc\.kw>([^<]*)<\/>类配方的生产力额外<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_manu_formula_spd__bd, desc_sub):
                        desc_match          = re.match(re_manu_formula_spd__bd, desc_sub)
                        match_mat_1         = riic_match_tl(desc_match.group(1), "item")
                        match_prod_1        = desc_match.group(2)
                        match_faction_skill = desc_match.group(3)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_prod_2        = riic_match_tl(desc_match.group(4), "item")
                        match_mat_2         = desc_match.group(5)
                        return f'When this Operator is assigned to a Factory, <@cc.kw>{match_mat_1}</> formula productivity <@cc.vup>{match_prod_1}</>; when an <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator is assigned to the same Factory, grants an additional <@cc.vup>{match_prod_2}</> to <@cc.kw>{match_mat_2}</> formula productivity'
                    # Speed cost (manu_formula_spd&cost_bd[100])
                    re_manu_formula_spd__cost_bd = r'^进驻制造站时，基建内（不包含副手及活动室使用者）每有1名<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员（最多<@cc\.kw>(\d+)<\/>名），<@cc\.kw>([^<]*)<\/>类配方的生产力<@cc\.vup>([\+\-\.0-9]*%)<\/>$'
                    if re.match(re_manu_formula_spd__cost_bd, desc_sub):
                        desc_match          = re.match(re_manu_formula_spd__cost_bd, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_cap           = desc_match.group(2)
                        match_mat           = riic_match_tl(desc_match.group(3), "item")
                        match_spd           = desc_match.group(4)
                        return f'When this Operator is assigned to a Factory, for each <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator in the Base (excluding Assistants and Activity Room users, caps at <@cc.kw>{match_cap}</>), <@cc.kw>{match_mat}</> productivity <@cc.vup>{match_spd}</>'
                    # manu_formula_spd&limit&cost
                    re_manu_formula_spd__limit__cost = r'^进驻制造站时，<@cc\.kw>([^<]*)<\/>类配方的生产力<@cc\.vup>([\+0-9%]*)<\/>，心情每小时消耗<@cc\.(vup|vdown)>([\+\-\.0-9]*)<\/>$'
                    if re.match(re_manu_formula_spd__limit__cost, desc_sub):
                        desc_match          = re.match(re_manu_formula_spd__limit__cost, desc_sub)
                        match_mat           = riic_match_tl(desc_match.group(1), "item")
                        match_spd           = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        return f'When this Operator is assigned to a Factory, <@cc.kw>{match_mat}</> formula related productivity <@cc.vup>{match_spd}</> and Morale consumed per hour <@cc.vup>{match_morale}</>'
                    # manu_prod_spd&bd[000]
                    re_manu_prod_spd__bd = r'^进驻制造站时，生产力<@cc\.vup>([\+0-9%]*)<\/>，基建内（不包含副手）每有1名<\$(cc\.[\.A-Za-z0-9]*)><@cc\.kw>[^<]*<\/><\/>干员（最多<@cc\.kw>([0-9]*)<\/>名），生产力额外<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_manu_prod_spd__bd, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd__bd, desc_sub)
                        match_spd_1         = desc_match.group(1)
                        match_term          = desc_match.group(2)
                        match_with          = riic_match_tl(match_term)
                        match_cap           = desc_match.group(3)
                        match_spd_2         = desc_match.group(4)
                        return f'When this Operator is assigned to a Factory, Productivity <@cc.vup>{match_spd_1}</>; for each <${match_term}><@cc.kw>{match_with}</></> Operator in base (excluding Assistants, caps at <@cc.kw>{match_cap}</>), additional Productivity <@cc.vup>{match_spd_2}</>'
                    # Speed together with
                    re_manu_prod_spd_double = r'^进驻制造站时，当与<@cc\.kw>([^<]*)<\/>在同一个制造站时，<@cc\.kw>([^<]*)<\/>类配方的生产力<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_manu_prod_spd_double, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd_double, desc_sub)
                        match_op            = riic_match_tl(desc_match.group(1), "op")
                        match_mat           = riic_match_tl(desc_match.group(2), "item")
                        match_prod          = desc_match.group(3)
                        return f'When this Operator is assigned to a Factory, <@cc.kw>{match_mat}</> formula productivity <@cc.vup>{match_prod}</> when <@cc.kw>{match_op}</> is assigned to the same Factory'
                    # Speed Morale (manu_prod_spd&limit&cost[101])
                    re_manu_prod_spd_limit_cost = r'^进驻制造站时，生产力<@cc\.vup>([\+0-9%]*)<\/>，心情每小时消耗<@cc\.(vdown|vup)>([\-\+\.0-9]*)<\/>$'
                    if re.match(re_manu_prod_spd_limit_cost, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd_limit_cost, desc_sub)
                        match_prod          = desc_match.group(1)
                        match_morale_desc   = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        return f'When this Operator is assigned to a Factory, Productivity <@cc.vup>{match_prod}</> and Morale consumed per hour <@cc.{match_morale_desc}>{match_morale}</>'
                    # Speed & Cap
                    re_manu_prod_spd_limit_cost_down = r'^进驻制造站时，生产力<@cc\.vup>([\+0-9%]*)<\/>，仓库容量上限<@cc\.(vdown|vup)>([\-\+0-9]*)<\/>$'
                    if re.match(re_manu_prod_spd_limit_cost_down, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd_limit_cost_down, desc_sub)
                        match_prod          = desc_match.group(1)
                        match_cap_desc      = desc_match.group(2)
                        match_cap           = desc_match.group(3)
                        return f'When this Operator is assigned to a Factory, Productivity <@cc.vup>{match_prod}</> and capacity limit <@cc.{match_cap_desc}>{match_cap}</>'
                    # (manu_prod_spd&manu[000])
                    re_manu_prod_spd_manu_1 = r'^进驻制造站时，当前制造站内其他干员提供的生产力<@cc\.vdown>全部归零<\/>（不包含根据设施数量提供加成的生产力），每个当前制造站内干员为当前制造站仓库容量上限<@cc\.vup>([+0-9]*)<\/>$'
                    if re.match(re_manu_prod_spd_manu_1, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd_manu_1, desc_sub)
                        match_cap           = desc_match.group(1)
                        return f"When this Operator is assigned to a Factory, the productivity contributed by all other Operators in that Factory <@cc.vdown>becomes 0</> (excluding productivity granted based on facility count), but every Operator in that Factory increases that Factory's Capacity limit by <@cc.vup>{match_cap}</>"
                    # (manu_prod_spd&manu[100])
                    re_manu_prod_spd_manu_2 = r'^进驻制造站时，当前制造站内其他干员提供的生产力<@cc\.vdown>全部归零<\/>（不包含根据设施数量提供加成的生产力），每个当前制造站内干员为当前制造站<@cc\.vup>([+0-9%]*)<\/>生产力，仓库容量上限<@cc\.vup>([+0-9]*)<\/>$'
                    if re.match(re_manu_prod_spd_manu_2, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd_manu_2, desc_sub)
                        match_prod          = desc_match.group(1)
                        match_cap           = desc_match.group(2)
                        return f"When this Operator is assigned to a Factory, the productivity contributed by all other Operators in that Factory <@cc.vdown>becomes 0</> (excluding productivity granted based on facility count), but every Operator in that Factory increases that Factory's Productivity by <@cc.vup>{match_prod}</> and Capacity limit by <@cc.vup>{match_cap}</>"
                    # manu_prod_spd_train&lv[000] // char_4226_veen
                    re_manu_prod_spd_train__lv = r'^进驻制造站时，训练室每级为当前制造站<@cc\.vup>([+0-9%]*)<\/>生产力，最多<@cc\.vup>([+0-9%]*)<\/>$'
                    if re.match(re_manu_prod_spd_train__lv, desc_sub):
                        desc_match          = re.match(re_manu_prod_spd_train__lv, desc_sub)
                        match_prod          = desc_match.group(1)
                        match_cap           = desc_match.group(2)
                        return f"When this Operator is assigned to a Factory, current Factory Productivity <@cc.vup>{match_prod}</> for every level of each Training Room level, up to <@cc.vup>{match_cap}</>"
                    # Cap by skill (manu_skill_limit[000])
                    re_manu_skill_limit = r'^进驻制造站时，当前制造站内每个<\$(cc\.[\.A-Za-z0-9]*)><@cc\.kw>(.+?)<\/><\/>技能为自身<@cc\.vup>([\+0-9]*)<\/>的仓库上限容量$'
                    if re.match(re_manu_skill_limit, desc_sub):
                        desc_match          = re.match(re_manu_skill_limit, desc_sub)
                        match_skill_id      = desc_match.group(1)
                        match_skill_name    = riic_match_tl(match_skill_id)
                        match_mat           = riic_match_tl(desc_match.group(1))
                        match_cap           = desc_match.group(3)
                        return f'When this Operator is assigned to a Factory, gain <@cc.vup>{match_cap}</> Storage Capacity for each <${match_skill_id}><@cc.kw>{match_skill_name}</></> skill in that Factory'
                    # Speed by Power Plants Robot
                    re_manu_token_prod_spd = r'^进驻制造站时，每有<@cc\.vup>([0-9]*)<\/>台<\$(cc\.[\.A-Za-z0-9]*)><@cc\.kw>[^<]*<\/><\/>进驻发电站，<@cc\.kw>([^<]*)<\/>类配方的生产力<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_manu_token_prod_spd, desc_sub):
                        desc_match          = re.match(re_manu_token_prod_spd, desc_sub)
                        match_every         = desc_match.group(1)
                        match_skill_id      = desc_match.group(2)
                        match_skill_name    = riic_match_tl(match_skill_id)
                        match_mat           = riic_match_tl(desc_match.group(3), "item")
                        match_prod          = desc_match.group(4)
                        return f'When this Operator is assigned to a Factory, <@cc.kw>{match_mat}</> productivity <@cc.vup>{match_prod}</> for {f'every <@cc.vup>{match_every}</>' if int(match_every) > 1 else "<@cc.vup>every</>"} <$cc.{match_skill_id}><@cc.kw>{match_skill_name}</></> assigned to a Power Plant'
                case "trade":
                    # trade_ord_closure[000] // char_4228_closur
                    re_trade_ord_closure = r'^进驻贸易站时，订单获取效率<@cc\.vup>(\+[0-9%]*)<\/>，固定获取<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>（不视作违约订单）$'
                    if re.match(re_trade_ord_closure, desc_sub):
                        desc_match          = re.match(re_trade_ord_closure, desc_sub)
                        match_eff           = desc_match.group(1)
                        match_skill         = desc_match.group(2)
                        match_name          = riic_match_tl(match_skill)
                        return f'When this Operator is assigned to a Trading Post, order acquisition efficiency <@cc.vup>{match_eff}</>, <${match_skill}><@cc.kw>{match_name}</></> will be obtained at a fixed rate (not considered as Defaulted trades).'
                    # trade_ord_limit__cost_P (Bellone : trade_ord_limit&cost_P[020])
                    re_trade_ord_limit__cost_P = r'^当与<@cc\.kw>([^<]*)<\/>在同一个贸易站时，心情每小时消耗<@cc\.vup>(-[\.0-9]*)<\/>，订单上限<@cc\.vup>(\+[0-9]*)<\/>$'
                    if re.match(re_trade_ord_limit__cost_P, desc_sub):
                        desc_match          = re.match(re_trade_ord_limit__cost_P, desc_sub)
                        match_char          = riic_match_tl(desc_match.group(1), "op")
                        match_morale        = desc_match.group(2)
                        match_limit         = desc_match.group(3)
                        return f'When this Operator is assigned to the same Trading Post as <@cc.kw>{match_char}</>, Morale consumed each hour <@cc.vup>{match_morale}</>, and order limit <@cc.vup>{match_limit}</>'
                    # *(trade_ord_spd_ext)
                    re_trade_ord_spd_ext = r'^进驻贸易站时，订单获取效率<@cc\.vup>(\+[0-9]*%)<\/>；当<@cc\.kw>([^<]*)<\/>在基建内时（不包含副手及活动室使用者），订单获取效率额外<@cc\.vup>(\+[0-9]*%)<\/>$'
                    if re.match(re_trade_ord_spd_ext, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd_ext, desc_sub)
                        match_eff           = desc_match.group(1)
                        match_char          = riic_match_tl(desc_match.group(2), "op")
                        match_eff_add       = desc_match.group(3)
                        return f'When this Operator is assigned to a Trading Post, order acquisition efficiency <@cc.vup>{match_eff}</>; When <@cc.kw>{match_char}</> is in the Base (excluding Assistants and Activity Room users), increase order acquisition efficiency by an additional <@cc.vup>{match_eff_add}</>'
                    # Trade together with (Exuter : trade_ord_spd&multiPar[100]) 
                    re_trade_ord_spd_multiPar = r'^进驻贸易站时，订单获取效率<@cc\.vup>([\+0-9%]*)<\/>；当与<@cc\.kw><\$(cc\.[\.A-Za-z0-9]*)>([^<]*)<\/><\/>在同一个贸易站时，订单获取效率额外<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_trade_ord_spd_multiPar, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd_multiPar, desc_sub)
                        match_spd_1         = desc_match.group(1)
                        match_term          = desc_match.group(2)
                        if match_term in json_term_effect["termDescriptionDict"].keys():
                            match_with      = riic_match_tl(match_term)
                        else :
                            match_op        = desc_match.group(3)
                            match_with      = riic_match_tl(match_op, "op")
                        match_spd_2         = desc_match.group(4)
                        return f'When this Operator is assigned to a Trading Post, order acquisition efficiency <@cc.vup>{match_spd_1}</>; if <${match_term}><@cc.kw>{match_with}</></> is assigned to the same Trading Post, additionally order acquisition efficiency <@cc.vup>{match_spd_2}</>'
                    # Trade faction
                    re_trade_ord_spd_par = r'^进驻贸易站时，同个贸易站中每有([0-9]*)名<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员，当前贸易站订单获取效率<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_trade_ord_spd_par, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd_par, desc_sub)
                        match_every         = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to a Trading Post, for every {"" if match_every == "1" else f'{match_every} '}<${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator in the same Trading Post, order acquisition efficiency <@cc.vup>{match_spd}</>'
                    # Trade share speed
                    re_trade_ord_spd_share = r'^进驻贸易站时，贸易站内除自身以外每名处于工作状态的干员<@cc\.vup>([\+0-9%]*)<\/>订单获取效率$'
                    if re.match(re_trade_ord_spd_share, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd_share, desc_sub)
                        match_spd           = desc_match.group(1)
                        return f'When this Operator is assigned to a Trading Post, other Operators working in the Trading Post have <@cc.vup>{match_spd}</> order acquisition efficiency'
                    # trade_ord_spd&limit&bd[002]
                    re_trade_ord_spd__limit__bd = r'^进驻贸易站时，订单获取效率<@cc\.vup>([+0-9%]*)<\/>，同时每有([0-9]*)层<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/>，则订单获取效率额外<@cc\.vup>([+0-9%]*)<\/>$'
                    if re.match(re_trade_ord_spd__limit__bd, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd__limit__bd, desc_sub)
                        match_eff           = desc_match.group(1)
                        match_every         = desc_match.group(2)
                        match_faction_skill = desc_match.group(3)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_eff_add       = desc_match.group(4)
                        return f'When this Operator is assigned to a Trading Post, order acquisition efficiency <@cc.vup>{match_eff}</>; for every {match_every} <${match_faction_skill}><@cc.kw>{match_faction_name}</></>, order acquisition efficiency <@cc.vup>{match_eff_add}</>'
                    # trade_ord_spd&limit_tag[000]
                    re_trade_ord_spd__limit_tag = r'^进驻贸易站时，订单上限<@cc\.vup>([\+0-9]*)<\/>，且每有一个<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/>干员进驻贸易站，订单获取效率<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_trade_ord_spd__limit_tag, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd__limit_tag, desc_sub)
                        match_limit         = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_eff           = desc_match.group(3)
                        return f'When this Operator is assigned to a Trading Post, order limit <@cc.vup>{match_limit}</>; for every <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator assigned to a Trading Post, order acquisition efficiency <@cc.vup>{match_eff}</>'
                    # (trade_ord_spd&tag[010])
                    re_trade_ord_spd__tag = r'^进驻贸易站时，订单获取效率<@cc\.vup>([+0-9%]*)<\/>，基建内（不包含副手及活动室）每有一间进驻<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>的设施，订单获取效率额外<@cc\.vup>([+0-9%]*)<\/>（最多<@cc\.kw>([0-9]*)<\/>间）$'
                    if re.match(re_trade_ord_spd__tag, desc_sub):
                        desc_match          = re.match(re_trade_ord_spd__tag, desc_sub)
                        match_eff           = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_eff_add       = desc_match.group(3)
                        match_facility      = desc_match.group(4)
                        return f'When this Operator is assigned to a Trading Post, order acquisition efficiency <@cc.vup>{match_eff}</>; for every facility in the Base with an <${match_faction_skill}><@cc.kw>{match_faction_name}</></> assigned (excluding Assistants and Activity Rooms), order acquisition efficiency <@cc.vup>{match_eff_add}</> (max <@cc.kw>{match_facility}</> facilities)'
                case "workshop":
                    # Cost reduce morale
                    re_workshop_formula_cost = r'^进驻加工站加工<@cc\.kw>([^<]*)<\/>时，心情消耗为<@cc\.kw>([0-9]*)<\/>的配方全部<@cc\.vup>([\+\-0-9]*)<\/>心情消耗$'
                    if re.match(re_workshop_formula_cost, desc_sub):
                        desc_match          = re.match(re_workshop_formula_cost, desc_sub)
                        match_mat           = riic_match_tl(desc_match.group(1), "item")
                        match_cost          = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        return f'When this Operator is assigned to the Workshop to process <@cc.kw>{match_mat}</>, reduces the Morale consumed by all corresponding formulas that cost <@cc.kw>{match_cost}</> Morale by <@cc.vup>{match_morale}</>'
                    # (workshop_formula_cost5[100])
                    re_workshop_formula_cost5 = r'^进驻加工站加工<@cc\.kw>([^<]*)<\/>材料时，心情消耗为<@cc\.kw>([0-9]*)<\/>的配方全部<@cc\.vup>([\+\-0-9]*)<\/>心情消耗$'
                    if re.match(re_workshop_formula_cost5, desc_sub):
                        desc_match          = re.match(re_workshop_formula_cost5, desc_sub)
                        match_mat           = riic_match_tl(desc_match.group(1), "item")
                        match_cost          = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        return f'When this Operator is assigned to the Workshop to process <@cc.kw>{match_mat}</> materials, any recipes with Morale cost of <@cc.kw>{match_cost}</> have <@cc.vup>{match_morale}</> Morale cost'
                    # (re_workshop_formula_device)
                    re_workshop_formula_device = r'^进驻加工站加工<@cc\.kw>([^<]*)<\/>材料时，副产品的产出概率提升<@cc\.vup>([0-9%]*)<\/>$'
                    if re.match(re_workshop_formula_device, desc_sub):
                        desc_match          = re.match(re_workshop_formula_device, desc_sub)
                        match_mat           = riic_match_tl(desc_match.group(1), "item")
                        match_byproduct     = desc_match.group(2)
                        return f'When this Operator is assigned to a Workshop to process <@cc.kw>{match_mat}</>-type materials, the production rate of byproduct increases by <@cc.vup>{match_byproduct}</>'
                    # workshop_formula_device[080] // char_4232_hbound
                    re_workshop_formula_device = r'^进驻加工站加工<@cc\.kw>([^<]*)<\/>或<@cc\.kw>([^<]*)<\/>时，副产品的产出概率提升<@cc\.vup>([0-9%]*)<\/>$'
                    if re.match(re_workshop_formula_device, desc_sub):
                        desc_match          = re.match(re_workshop_formula_device, desc_sub)
                        match_mat_1         = riic_match_tl(desc_match.group(1), "item")
                        match_mat_2         = riic_match_tl(desc_match.group(2), "item")
                        match_byproduct     = desc_match.group(3)
                        return f'When this Operator is assigned to a Workshop to process <@cc.kw>{match_mat_1}</> or <@cc.kw>{match_mat_2}</>, the production rate of byproduct increases by <@cc.vup>{match_byproduct}</>'
                    # workshop_formula_drop
                    re_workshop_formula_drop = r'进驻加工站加工<@cc\.kw>([^<]*)<\/>产出<@cc\.kw>([^<]*)<\/>品质的副产品时，副产品必定为<@cc\.kw>([^<]*)<\/>'
                    if re.match(re_workshop_formula_drop, desc_sub):
                        desc_match          = re.match(re_workshop_formula_drop, desc_sub)
                        match_mat_1         = riic_match_tl(desc_match.group(1), "item")
                        match_tier          = desc_match.group(2)
                        match_mat_2         = riic_match_tl(desc_match.group(3), "item")
                        return f'When this Operator is assigned to the Workshop to process <@cc.kw>{match_mat_1}</>, any byproducts of <@cc.kw>{match_tier}</> quality produced will be <@cc.kw>{match_mat_2}</>'
                    # workshop_proc_probability
                    re_workshop_proc_probability =r'^进驻加工站加工<@cc\.kw>([^<]*)<\/>时，副产品的产出概率提升<@cc\.vup>([0-9%]*)<\/>$'
                    if re.match(re_workshop_proc_probability, desc_sub):
                        desc_match          = re.match(re_workshop_proc_probability, desc_sub)
                        match_mat           = riic_match_tl(desc_match.group(1), "item")
                        match_byproduct     = desc_match.group(2)
                        return f'When this Operator is assigned to the Workshop to process <@cc.kw>{match_mat}</>, the production rate of byproduct increases by <@cc.vup>{match_byproduct}</>'
                case "train":
                    # Train Class Morale Down
                    re_train_cost_profession = r'^进驻训练室协助<@cc\.kw>([^<]*)<\/>干员训练专精技能至<@cc\.vup>([1-3])<\/>级时，心情每小时消耗<@cc\.vdown>([\+\-0-9]*)<\/>$'
                    if re.match(re_train_cost_profession, desc_sub):
                        desc_match          = re.match(re_train_cost_profession, desc_sub)
                        match_class         = riic_match_tl(desc_match.group(1), "class")
                        match_spec          = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, Morale consumed per hour <@cc.vdown>{match_morale}</> when training a <@cc.kw>{match_class}</> Operator\'s skill to Specialization Level <@cc.vup>{match_spec}</>'
                    # Train Skill point
                    re_train_spd_bd = r'^进驻训练室协助位时，心情每小时消耗<@cc\.vdown>([\+\-0-9]*)<\/>，每<@cc\.vup>([0-9]*)<\/>点<\$(cc\.[^>]*)><@cc\.rem>[^<]*<\/><\/><@cc\.vup>([\+0-9%]*)<\/>专精技能训练速度$'
                    if re.match(re_train_spd_bd, desc_sub):
                        desc_match          = re.match(re_train_spd_bd, desc_sub)
                        match_morale        = desc_match.group(1)
                        match_every         = desc_match.group(2)
                        match_skill_id      = desc_match.group(3)
                        match_skill_name    = riic_match_tl(match_skill_id)
                        match_spd           = desc_match.group(4)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, Morale consumed per hour <@cc.vdown>{match_morale}</>, and every <@cc.vup>{match_every}</> <${match_skill_id}><@cc.rem>{match_skill_name}</></> gives <@cc.vup>{match_spd}</> Specialization training speed'
                    # train_spd_branch (JIC)
                    re_train_spd_branch = r'进驻训练室协助位时，如果训练位干员分支为<@cc\.kw>([^<]*)<\/>，则专精技能训练速度额外<@cc\.vup>([\+0-9%]*)<\/>'
                    if re.match(re_train_spd_branch, desc_sub):
                        desc_match          = re.match(re_train_spd_branch, desc_sub)
                        match_branch        = riic_match_tl(desc_match.group(1), "branch")
                        match_spd           = desc_match.group(2)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, if the trainee\'s Job Branch is <@cc.kw>{match_branch}</>, Specialization training speed <@cc.vup>{match_spd}</>'
                    # train_spd_branches // char_4247_oxi
                    re_train_spd_branches = r'进驻训练室协助位时，如果训练位干员分支为<@cc\.kw>([^<]*)<\/>或<@cc\.kw>([^<]*)<\/>，则专精技能训练速度额外<@cc\.vup>([\+0-9%]*)<\/>'
                    if re.match(re_train_spd_branches, desc_sub):
                        desc_match          = re.match(re_train_spd_branches, desc_sub)
                        match_branch_1      = riic_match_tl(desc_match.group(1), "branch")
                        match_branch_2      = riic_match_tl(desc_match.group(2), "branch")
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, if the trainee\'s Job Branch is <@cc.kw>{match_branch_1}</> or <@cc.kw>{match_branch_2}</>, Specialization training speed <@cc.vup>{match_spd}</>'
                    # train_spd_doubleProf3[000]
                    re_train_spd_doubleProf3_000 = r'^进驻训练室协助位时，<@cc\.kw>([^<]*)<\/>与<@cc\.kw>([^<]*)<\/>干员的专精技能训练速度<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_train_spd_doubleProf3_000, desc_sub):
                        desc_match          = re.match(re_train_spd_doubleProf3_000, desc_sub)
                        match_class_1       = riic_match_tl(desc_match.group(1), "class")
                        match_class_2       = riic_match_tl(desc_match.group(2), "class")
                        match_spd           = desc_match.group(3)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, <@cc.kw>{match_class_1}</> and <@cc.kw>{match_class_2}</> Operators\' Specialization training speed <@cc.vup>{match_spd}</>'
                    # train_spd_doubleProf3[100]
                    re_train_spd_doubleProf3_100 = r'^进驻训练室协助位时，<@cc\.kw>([^<]*)<\/>与<@cc\.kw>([^<]*)<\/>干员的专精技能训练速度<@cc\.vup>([\+0-9%]*)<\/>，心情每小时消耗<@cc\.vdown>([\+\.0-9]*)<\/>$'
                    if re.match(re_train_spd_doubleProf3_100, desc_sub):
                        desc_match          = re.match(re_train_spd_doubleProf3_100, desc_sub)
                        match_class_1       = riic_match_tl(desc_match.group(1), "class")
                        match_class_2       = riic_match_tl(desc_match.group(2), "class")
                        match_spd           = desc_match.group(3)
                        match_morale        = desc_match.group(4)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, <@cc.kw>{match_class_1}</> and <@cc.kw>{match_class_2}</> Operators\' Specialization training speed <@cc.vup>{match_spd}</>, Morale consumed per hour <@cc.vdown>{match_morale}</>'
                    
                    # Train Class Specialize
                    re_train_spd_profession2 = r'^进驻训练室协助位时，<@cc\.kw>([^<]*)<\/>干员的专精技能训练速度<@cc\.vup>([\+0-9%]*)<\/>，如果本次训练专精技能至<@cc\.vup>(\d)<\/>级，则训练速度额外<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_train_spd_profession2, desc_sub):
                        desc_match          = re.match(re_train_spd_profession2, desc_sub)
                        match_class         = riic_match_tl(desc_match.group(1), "class")
                        match_speed_1       = desc_match.group(2)
                        match_spec          = desc_match.group(3)
                        match_speed_2       = desc_match.group(4)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, increases the Specialization training speed of <@cc.kw>{match_class}</> Operators by <@cc.vup>{match_speed_1}</>, and further increases this speed by <@cc.vup>{match_speed_2}</> if training the skill to Specialization Level <@cc.vup>{match_spec}</>'
                    # train_spd&profession3[191]
                    re_train_spd__profession3 = r'^进驻训练室协助位时，<@cc\.kw>([^<]*)<\/>干员的专精技能训练速度<@cc\.vup>([\+0-9%]*)<\/>，如果训练位干员分支为<@cc\.kw>([^<]*)<\/>，则训练速度额外<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_train_spd__profession3, desc_sub):
                        desc_match          = re.match(re_train_spd__profession3, desc_sub)
                        match_class         = riic_match_tl(desc_match.group(1), "class")
                        match_speed_1       = desc_match.group(2)
                        match_branch        = riic_match_tl(desc_match.group(3), "branch")
                        match_speed_2       = desc_match.group(4)
                        return f'When this Operator is assigned to be the Trainer in the Training Room, <@cc.kw>{match_class}</> Operators\' Specialization training speed <@cc.vup>{match_speed_1}</>; if the trainee\'s Job Branch is <@cc.kw>{match_branch}</>, training speed will be further increased by <@cc.vup>{match_speed_2}</>'
                case "dorm":
                    # Dorm morale by Empty Recruit slot
                    re_dorm_hireToRecAll = r'^进驻宿舍时，该宿舍内所有干员心情每小时恢复<@cc\.vup>([\+\-\.0-9]*)<\/>，同时每个招募位（不包含初始招募位）额外<@cc\.vup>([\+\-\.0-9]*)<\/>恢复效果（叠加后的最终值同种效果取最高）$'
                    if re.match(re_dorm_hireToRecAll, desc_sub):
                        desc_match          = re.match(re_dorm_hireToRecAll, desc_sub)
                        match_morale_1      = desc_match.group(1)
                        match_morale_2      = desc_match.group(2)
                        return f'When this Operator is assigned to a Dormitory, restores <@cc.vup>{match_morale_1}</> Morale per hour to all Operators assigned to that Dormitory, and every recruit slot (excluding initial slot), restores another <@cc.vup>{match_morale_2}</> (Only the strongest stacked effect of this type takes place)'
                    # dorm_rec_all&tired[100] // char_1022_flwr2
                    re_dorm_rec_all__tired = r'^进驻宿舍时，该宿舍内心情<@cc\.vup>([0-9]*)<\/>以下的干员恢复效果额外<@cc\.vup>([\+\-\.0-9]*)<\/>（同种效果取最高）$'
                    if re.match(re_dorm_rec_all__tired, desc_sub):
                        desc_match          = re.match(re_dorm_rec_all__tired, desc_sub)
                        match_morale_1      = desc_match.group(1)
                        match_morale_2      = desc_match.group(2)
                        return f'When this Operator is assigned to a Dormitory, restores an additional <@cc.vup>{match_morale_2}</> Morale to Operators assigned to that Dormitory whose Morale is below <@cc.vup>{match_morale_1}</> (Strongest effect of the same type applies)'
                    # dorm_rec_all&unfull
                    re_dorm_rec_all__unfull = r'^进驻宿舍时，该宿舍内所有干员的心情每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>；同时该宿舍每有<@cc\.kw>([0-9])<\/>名心情未满的干员，则恢复效果额外<@cc\.vup>([\+\.0-9]*)<\/>（同种效果取最高）$'
                    if re.match(re_dorm_rec_all__unfull, desc_sub):
                        desc_match          = re.match(re_dorm_rec_all__unfull, desc_sub)
                        match_morale_1      = desc_match.group(1)
                        match_every         = desc_match.group(2)
                        match_morale_2      = desc_match.group(3)
                        return f'When this Operator is assigned to a Dormitory, restores <@cc.vup>{match_morale_1}</> Morale per hour to all Operators assigned to that Dormitory; for every <@cc.kw>{match_every}</> Operator whose Morale is not full in that Dormitory, restore an additional <@cc.vup>{match_morale_2}</> (Only the strongest effect of this type applies)'
                    # Dorm group addition morale
                    re_dorm_rec_single_power = r'^进驻宿舍时，使该宿舍内除自身以外心情未满的某个干员每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>（同种效果取最高），如果目标是<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员，则恢复效果额外<@cc\.vup>([\+\.0-9]*)<\/>$'
                    if re.match(re_dorm_rec_single_power, desc_sub):
                        desc_match          = re.match(re_dorm_rec_single_power, desc_sub)
                        match_morale_1      = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_morale_2      = desc_match.group(3)
                        return f'When this Operator is assigned to a Dormitory, restores <@cc.vup>{match_morale_1}</> Morale per hour to all other Operators assigned to that Dormitory whose Morale is not full (Only the strongest effect of this type takes place); if the target is a <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator, further increases Morale restored by <@cc.vup>{match_morale_2}</>'
                    # dorm_rec_single&tag[000]
                    re_dorm_rec_single__tag = r'^进驻宿舍时，使该宿舍内除自身以外心情未满的某个干员每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>（同种效果取最高），如果目标是<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>成员和<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>，则恢复效果额外<@cc\.vup>([\+\.0-9]*)<\/>$'
                    if re.match(re_dorm_rec_single__tag, desc_sub):
                        desc_match          = re.match(re_dorm_rec_single__tag, desc_sub)
                        match_morale_1      = desc_match.group(1)
                        match_faction_skill_1 = desc_match.group(2)
                        match_faction_name_1  = riic_match_tl(match_faction_skill_1)
                        match_faction_skill_2 = desc_match.group(3)
                        match_faction_name_2  = riic_match_tl(match_faction_skill_2)
                        match_morale_2      = desc_match.group(4)
                        return f'When this Operator is assigned to a Dormitory, restores <@cc.vup>{match_morale_1}</> Morale per hour to another Operator assigned to that Dormitory whose Morale is not full (Only the strongest effect of this type takes place); if the target is a member of <${match_faction_skill_1}><@cc.kw>{match_faction_name_1}</></> or <${match_faction_skill_2}><@cc.kw>{match_faction_name_2}</></>, further increases Morale restored by <@cc.vup>{match_morale_2}</>'
                    # Dorm all morale by faction
                    re_dorm_rec_all_group = r'^进驻宿舍时，基建内（不包含副手及活动室使用者）每名<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>干员为该宿舍内所有干员心情每小时恢复速度<@cc\.vup>([\+\.0-9]*)<\/>（最多生效<@cc\.kw>([0-9]*)<\/>名，且同种效果取最高）$'
                    if re.match(re_dorm_rec_all_group, desc_sub):
                        desc_match          = re.match(re_dorm_rec_all_group, desc_sub)
                        match_faction_skill = desc_match.group(1)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_morale        = desc_match.group(2)
                        match_cap           = desc_match.group(3)
                        return f'When this Operator is assigned to a Dormitory, Morale recovery per hour of all Operators in that Dormitory <@cc.vup>{match_morale}</> for each <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator in the Base (excluding Assistants and Activity Room users, caps at <@cc.kw>{match_cap}</> Operators, strongest effect of the same type applies)'
                    # (dorm_rec_all&lv[100])
                    re_dorm_rec_all__lv = r'^进驻宿舍时，该宿舍内所有干员的心情每小时恢复<@cc\.vup>([\+\.0-9]*)<\/>，同时当前宿舍每级为恢复效果额外<@cc\.vup>([\+\.0-9]*)<\/>（叠加后的最终值同种效果取最高）$'
                    if re.match(re_dorm_rec_all__lv, desc_sub):
                        desc_match          = re.match(re_dorm_rec_all__lv, desc_sub)
                        match_morale        = desc_match.group(1)
                        match_morale_extra  = desc_match.group(2)
                        return f'When this Operator is assigned to a Dormitory, restores <@cc.vup>{match_morale}</> Morale per hour to all Operators assigned to that Dormitory, and every level of that Dormitory increases restoration by another <@cc.vup>{match_morale_extra}</> (Only the strongest stacked effect of this type takes place)'
                case "hire":
                    # Speed Morale
                    re_hire_spd_cost = r'^进驻人力办公室时，人脉资源的联络速度<@cc\.vup>([\+0-9%]*)<\/>，心情每小时消耗<@cc\.vdown>([\+\-\.[0-9]*)<\/>$'
                    if re.match(re_hire_spd_cost, desc_sub):
                        desc_match          = re.match(re_hire_spd_cost, desc_sub)
                        match_spd           = desc_match.group(1)
                        match_morale        = desc_match.group(2)
                        return f'When this Operator is assigned to the HR Office, HR contacting speed <@cc.vup>{match_spd}</> and Morale consumed per hour <@cc.vdown>{match_morale}</>'
                    # Speed Morale Char (hire_spd_cost&char[001])
                    re_hire_spd_cost_char = r'^进驻人力办公室时，人脉资源的联络速度<@cc\.vup>([\+0-9%]*)<\/>，心情每小时消耗<@cc\.(vdown|vup)>([\+\-\.[0-9]*)<\/>，如果<@cc\.kw>(.+?)<\/>进驻在<@cc\.kw>(.+?)<\/>，则人脉资源的联络速度额外<@cc\.vup>([\+0-9%]*)<\/>$'
                    if re.match(re_hire_spd_cost_char, desc_sub):
                        desc_match          = re.match(re_hire_spd_cost_char, desc_sub)
                        match_spd_1         = desc_match.group(1)
                        match_morale_desc   = desc_match.group(2)
                        match_morale        = desc_match.group(3)
                        match_op            = riic_match_tl(desc_match.group(4), "op")
                        match_room          = riic_match_tl(desc_match.group(5), "room")
                        match_spd_2         = desc_match.group(6)
                        return f'When this Operator is assigned to the HR Office, HR contacting speed <@cc.vup>{match_spd_1}</>, Morale consumed per hour <@cc.{match_morale_desc}>{match_morale}</>; if <@cc.kw>{match_op}</> is assigned to the <@cc.kw>{match_room}</>, HR contacting speed increases by a further <@cc.vup>{match_spd_2}</>'
                    # re_hire_spd_tag
                    re_hire_spd_tag = r'^进驻人力办公室时，人脉资源的联络速度<@cc\.vup>([\+0-9%]*)<\/>，基建内（不包含副手及活动室）每有一间进驻<\$(cc\.[^>]*)><@cc\.kw>[^<]*<\/><\/>的设施，联络速度额外<@cc\.vup>([\+0-9%]*)<\/>（最多<@cc\.kw>([0-9]*)<\/>间）$'
                    if re.match(re_hire_spd_tag, desc_sub):
                        desc_match          = re.match(re_hire_spd_tag, desc_sub)
                        match_spd           = desc_match.group(1)
                        match_tag_skill     = desc_match.group(2)
                        match_tag_name      = riic_match_tl(match_tag_skill)
                        match_spd_add       = desc_match.group(3)
                        match_max           = desc_match.group(4)
                        return f'When this Operator is assigned to the HR Office, HR contacting speed <@cc.vup>{match_spd}</>; for every facility in the Base with an <${match_tag_skill}><@cc.kw>{match_tag_name}</></> assigned (excluding Assistants and Activity Rooms), HR contacting speed <@cc.vup>{match_spd_add}</> (max <@cc.kw>{match_max}</> facilities)'
                case "meet":
                    # meet_spd&bd[999]
                    re_meet_spd__bd_999 = r'^进驻会客室时，线索搜集速度提升<@cc\.vup>([\+0-9%]*)<\/>，当与<@cc\.kw>([^<]*)<\/>进驻会客室一起工作时，更容易获得线索板上尚未拥有的线索$'
                    if re.match(re_meet_spd__bd_999, desc_sub):
                        desc_match          = re.match(re_meet_spd__bd_999, desc_sub)
                        match_spd           = desc_match.group(1)
                        match_op            = riic_match_tl(desc_match.group(2), "op")
                        return f'When this Operator is assigned to the Reception Room, increases Clue search speed by <@cc.vup>{match_spd}</>, and when assigned together with <@cc.kw>{match_op}</>, increases the likelihood of obtaining clues that are not on the Clue Board'
                    # meet_spd&cost
                    re_meet_spd__cost = r'^进驻会客室时，线索搜集速度提升<@cc\.vup>([0-9%]*)<\/>，心情每小时消耗<@cc\.vdown>([\+0-9]*)<\/>$'
                    if re.match(re_meet_spd__cost, desc_sub):
                        desc_match          = re.match(re_meet_spd__cost, desc_sub)
                        match_spd           = desc_match.group(1)
                        match_morale        = desc_match.group(2)
                        return f'When this Operator is assigned to the Reception Room, increases Clue search speed by <@cc.vup>{match_spd}</>, and Morale consumed per hour by <@cc.vdown>{match_morale}</>'
                    # meet_spd&cost_char[000] // char_4231_clemnt
                    re_meet_spd__cost_char = r'^与其他干员进驻会客室一起工作时，线索搜集速度提升<@cc\.vup>([0-9%]*)<\/>，心情每小时消耗<@cc\.vdown>([\+0-9]*)<\/>$'
                    if re.match(re_meet_spd__cost_char, desc_sub):
                        desc_match          = re.match(re_meet_spd__cost_char, desc_sub)
                        match_spd           = desc_match.group(1)
                        match_morale        = desc_match.group(2)
                        return f'When this Operator is assigned to the Reception Room together with another operator, increases Clue search speed by <@cc.vup>{match_spd}</>, and Morale consumed per hour by <@cc.vdown>{match_morale}</>'
                    # Speed by Recruit slot
                    re_meet_spd_clue = r'^进驻会客室时，每个招募位（不包含初始招募位）提升<@cc\.vup>([0-9%]*)<\/>线索搜集速度$'
                    if re.match(re_meet_spd_clue, desc_sub):
                        desc_match          = re.match(re_meet_spd_clue, desc_sub)
                        match_spd           = desc_match.group(1)
                        return f'When this Operator is assigned to the Reception Room, every Recruit slot (Default slots do not count) increases Clue search speed by <@cc.vup>{match_spd}</>'
                    # Speed by op in Dorm ? [meet_spd_ext&P[000]]
                    re_meet_spd_ext_P = r'^进驻会客室时，如果<@cc\.kw>([^<]*)<\/>进驻在宿舍，则线索搜集速度额外提升<@cc\.vup>([0-9%]*)<\/>$'
                    if re.match(re_meet_spd_ext_P, desc_sub):
                        desc_match          = re.match(re_meet_spd_ext_P, desc_sub)
                        match_op            = riic_match_tl(desc_match.group(1), "op")
                        match_spd           = desc_match.group(2)
                        return f'When this Operator is assigned to the Reception Room, if <@cc.kw>{match_op}</> is assigned to a Dormitory, Clue search speed increases by <@cc.vup>{match_spd}</>'
                    # Speed not own when exchange
                    re_meet_spd_notOwned_exchange = r'^进驻会客室时，处于线索交流时更容易获得线索板上尚未拥有的线索$'
                    if re.match(re_meet_spd_notOwned_exchange, desc_sub):
                        return f'When this Operator is assigned to the Reception Room, if in Clue Exchange, increases the likelihood of obtaining clues that are not on the Clue Board'
                    # meet_spd_notOwned_P
                    re_meet_spd_notOwned_P = r'^进驻会客室时，更容易获得线索板上尚未拥有的线索，若<@cc\.kw>([^<]*)<\/>进驻控制中枢，则线索搜集速度提升<@cc\.vup>([0-9%]*)<\/>$'
                    if re.match(re_meet_spd_notOwned_P, desc_sub):
                        desc_match          = re.match(re_meet_spd_notOwned_P, desc_sub)
                        match_op            = riic_match_tl(desc_match.group(1), "op")
                        match_spd           = desc_match.group(2)
                        return f'When this Operator is assigned to the Reception Room, increases the likelihood of obtaining clues that are not on the Clue Board; if <@cc.kw>{match_op}</> is assigned to the Control Center, Clue search speed increases by <@cc.vup>{match_spd}</>'
                    # Speed faction
                    re_meet_spd_sami = r'^进驻会客室时，线索搜集速度提升<@cc\.vup>([\+0-9%]*)<\/>，与其他<\$(cc\.[^>]*)><@cc\.kw>[^>]*<\/><\/>进驻会客室一起工作时，线索搜集速度额外提升<@cc\.vup>([\+0-9%]*)<\/>(，自身心情每小时消耗<@cc\.vdown>([\+\-\.0-9]*)<\/>|)$'
                    if re.match(re_meet_spd_sami, desc_sub):
                        desc_match          = re.match(re_meet_spd_sami, desc_sub)
                        match_spd_1         = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_spd_2         = desc_match.group(3)
                        match_morale        = desc_match.group(5) if desc_match.group(4) else ""
                        return f'When this Operator is assigned to the Reception Room, increases Clue search speed by <@cc.vup>{match_spd_1}</>, and when assigned together with another <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator, increases Clue search speed by an additional <@cc.vup>{match_spd_2}</>{f' while self Morale loss per hour <@cc.vdown>{match_morale}</>' if match_morale else ""}'
                    # meet_spd&sami[210]
                    re_meet_spd__sami = r'进驻会客室时，线索搜集速度提升<@cc\.vup>([\+0-9%]*)<\/>，与其他<\$(cc\.[^>]*)><@cc\.kw>[^>]*<\/><\/>干员进驻会客室一起工作时，线索搜集速度额外提升<@cc\.vup>([\+0-9%]*)<\/>'
                    if re.match(re_meet_spd__sami, desc_sub):
                        desc_match          = re.match(re_meet_spd__sami, desc_sub)
                        match_spd_1         = desc_match.group(1)
                        match_faction_skill = desc_match.group(2)
                        match_faction_name  = riic_match_tl(match_faction_skill)
                        match_spd_2         = desc_match.group(3)
                        return f'When this Operator is assigned to the Reception Room, increases Clue search speed by <@cc.vup>{match_spd_1}</>, and when assigned together with another <${match_faction_skill}><@cc.kw>{match_faction_name}</></> Operator, increases Clue search speed by an additional <@cc.vup>{match_spd_2}</>'
                case "recycle":
                    return desc_sub
                case _ :
                    printr(f'{R}How did you get here BAKA !!! {RE}: mode = {R}{mode}')   
            
            return desc_sub
        
        def riic_match_tl(desc : str, extra : str = "") -> str:
            '''
                desc = Description to TL
                
                extra = Extra parameter for certain things
                
                ---
                
                **Desc - Extra**
                
                **cc.g.([^<]*)** - group skill
                    - default name
                    
                **<@cc.kw>([^<]*)</>** - keyword
                    - **item** -> for item Name
                    - **branch** -> for Archetype subclass
                    - **class** -> for operator Class
                    - **op** -> for operator Name
                    - **room** -> for RIIC room Type
            '''
            # Base skill term (cc)
            if re.match(r'^cc\.([\.\_A-Za-z0-9]*)$', desc) or extra.lower() == "skill":
                return json_term_effect["termDescriptionDict"][desc]["termName"] if desc in json_term_effect["termDescriptionDict"].keys() else desc.split(".")[-1].capitalize()
            else:
                match extra.lower():
                    case "item":
                        mat_tl = {
                                    "任意类材料"    : "any material",
                                    "作战记录"      : "Battle Record",
                                    "贵金属"        : "Precious Metal",
                                    "精英材料"      : "Elite materials",
                                    "芯片"          : "Chips",
                                    "技巧概要"      : "Skill Summaries",
                                    "基建材料"      : "Building material",
                        }
                        if desc in mat_tl:
                            return mat_tl[desc]
                        else:
                            for item in json_item_TL:
                                if desc == item["name_cn"]:
                                    return item["name_en"] or item["name_cn"]
                            printr(f'riic_match_tl : {Y}"item"{RE} case - {Y}{desc}')
                    case "branch":
                        return json_subclass["subclass"][subProfDict[desc]]["en"] or json_subclass["subclass"][subProfDict[desc]]["tl"]
                    case "char" | "op":
                        return [json_character[op_key]["appellation"] for op_key in json_character.keys() if desc == json_character[op_key]["name"]][0]
                    case "class":
                        class_tl = {
                                        "先锋" : "Vanguard",    "近卫"  : "Guard",      "重装" : "Defender",    "狙击" : "Sniper",
                                        "术师" : "Caster",      "医疗"  : "Medic",      "辅助" : "Supporter",   "特种" : "Specialist"
                                    }
                        return class_tl[desc]
                    case "room":
                        room_tl = {
                                    "控制中枢"  : "Control Center",
                                    "发电站"    : "Power Plant",
                                    "制造站"    : "Factory",
                                    "贸易站"    : "Trading Post",
                                    "宿舍"      : "Dormitory",
                                    "活动室"    : "Activity Room",
                                    "加工站"    : "Workshop",
                                    "办公室"    : "Office",
                                    "训练室"    : "Training Room",
                                    "回收站"    : "回收站", # Yet Another Wave
                                    "会客室"    : "Reception Room",
                                    "电梯间"    : "Elevator",
                                    "走廊"      : "Corridor"
                                }
                        if desc in room_tl:
                            return room_tl[desc]
                        else:
                            printr(f'riic_match_tl : {Y}"room"{RE} case - {Y}{desc}')
                    case _:
                        printr(f'riic_match_tl : {R}new case{RE} - {Y}{desc}')
            return desc.replace("；", "; ")
        
        return riic_mode_tl(desc, mode)

    riic_tl_dict = riic_en_dict()

    for riic in json_building["buffs"].keys(): # [key for key in json_building["buffs"].keys() if key not in json_buildingEN["buffs"].keys()]
        riic_value : dict[str, str] = json_building["buffs"][riic]
        if riic not in json_riicTL.keys(): # if riic not in json_riicTL.keys() and not riic_tl_dict.get(riic_value["description"], None):
            json_riicTL["buffs"][riic] = {
                                    "buffName"      :   json_buildingEN["buffs"][riic]["buffName"] if riic in json_buildingEN["buffs"].keys() else riic_value["buffName"],
                                    "skillIcon"     :   json_building["buffs"][riic]["skillIcon"],
                                    "desc"          :   riic_value["description"],
                                    "description"   :   riic_tl_dict.get(riic_value["description"], riic_tl(riic_value["description"], riic.split("_")[0]))
                                }
    
    return json_riicTL

template = '''
                    # 
                    re_ = r'^$'
                    if re.match(re_, desc_sub):
                        desc_match          = re.match(re_, desc_sub)
                        match_= desc_match.group(1)
                        match_= desc_match.group(2)
                        match_= desc_match.group(3)
                        return f''
'''

if __name__ == "__main__":
    script_result(riic_tl_json(), True)
    print(template)
else:
    with open("json/puppiiz/riic_data.json", "w", encoding = "utf-8") as filepath :
        json.dump(riic_tl_json(), filepath, indent = 4, ensure_ascii = False)