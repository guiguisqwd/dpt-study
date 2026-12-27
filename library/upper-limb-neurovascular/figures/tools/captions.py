"""Figure file names and bilingual captions (also used as the SVG titles). number -> (file name, English, Chinese)."""
CAP = {
 1: ('一条通路与五个通道', 'The route from the first rib to the palm: one arterial trunk, three name changes and five passages (right side, anterior view)', '从第 1 肋到手掌的路线：一条动脉主干、三次改名和五个通道（右侧，前面观）'),
 2: ('腋窝的四壁与内容', 'The axilla: its four walls and its contents (right side; anterior view and schematic cross-section)', '腋窝：四个壁和内容（右侧；前面观和横断面示意）'),
 3: ('胸大肌胸小肌与锁骨下肌', 'Pectoralis major, pectoralis minor and subclavius with origins and insertions (right side, anterior view)', '胸大肌、胸小肌和锁骨下肌及其起止点（右侧，前面观）'),
 4: ('背阔肌与掌短肌', 'Latissimus dorsi (posterior view) and palmaris brevis (palm) with origins and insertions (right side)', '背阔肌（后面观）和掌短肌（手掌）及其起止点（右侧）'),
 5: ('腋动脉的三段与六个分支', 'The axillary artery: three parts divided by pectoralis minor, and six branches (right side, anterior view)', '腋动脉：被胸小肌分成的三段和六个分支（右侧，前面观）'),
 6: ('肱动脉桡动脉尺动脉与肘周吻合', 'Brachial, radial and ulnar arteries with the collateral circulation around the elbow (right side, anterior view)', '肱动脉、桡动脉、尺动脉和肘关节周围的侧支循环（右侧，前面观）'),
 7: ('上肢浅静脉与深静脉', 'Superficial and deep veins of the upper limb (right side, anterior view)', '上肢的浅静脉和深静脉（右侧，前面观）'),
 8: ('腋淋巴结五群与上肢淋巴回流', 'The five groups of axillary lymph nodes and the lymph drainage of the upper limb (right side, anterior view)', '腋淋巴结的五群和上肢的淋巴回流（右侧，前面观）'),
 9: ('臂丛三束与腋动脉', 'The three cords of the brachial plexus around the axillary artery, and the nerves beside the brachial artery (right side, anterior view)', '臂丛三束围绕腋动脉的排列，以及肱动脉旁的神经（右侧，前面观）'),
 10: ('腋窝后壁的三个间隙', 'Three gaps behind the axilla: quadrangular space, triangular space and triangular interval (right side, posterior view)', '腋窝后方的三个间隙：四边孔、三边孔和肱三头肌间隙（右侧，后面观）'),
 11: ('肘窝与前臂的四股神经血管', 'The cubital fossa and the four neurovascular strands of the forearm (right side, anterior view)', '肘窝和前臂的四股神经血管（右侧，前面观）'),
 12: ('腕管与腕尺管横断面', 'Carpal tunnel and ulnar canal: schematic cross-section of the right wrist seen from the distal side', '腕管和腕尺管：右腕横断面示意（从远侧看）'),
 13: ('掌浅弓掌深弓与指神经', 'Superficial and deep palmar arches with the digital nerves (right palm)', '掌浅弓、掌深弓和指神经（右手掌）'),
 14: ('上肢皮神经与皮节', 'Cutaneous nerves and dermatomes of the upper limb (right side, anterior view)', '上肢的皮神经分布和皮节（右侧，前面观）'),
 15: ('上肢的脉搏点', 'Pulse points of the upper limb (right side, anterior view)', '上肢的脉搏点（右侧，前面观）'),
 16: ('胸廓出口的三个狭窄处', 'Three narrow places of the thoracic outlet (right side, anterior view)', '胸廓出口的三个狭窄处（右侧，前面观）'),
 17: ('神经血管束上的八个穴位', 'Eight acupoints over the neurovascular bundle (right side, anterior view)', '神经血管束上的 8 个穴位（右侧，前面观）'),
}


def cap(n):
    return CAP[int(n)]
