"""Figures 08-09: the sacral plexus on the pelvic wall, and the posterior nerves of the sacroiliac region."""
from pelvfig import *  # noqa: F401,F403


def register(fig):

    @fig('08')
    def sacral_plexus():
        f = Fig('08', 1700, 1150, 'Sacral plexus on the right pelvic wall, anterior view', '骶丛在右侧盆壁上：前面观')
        K = 4300
        a = Stage(f, 'ant', -0.055, -0.900, 480, 620, K)
        clip_begin(f, 30, 120, 780, 950)
        a.bones(('femur',), op=0.5); a.bones(('l5',)); a.bones(('sacrum', 'coccyx'), fill=SHADE); a.bones(('hip-bone',))
        foramina(a, f, sides=(1,), kind='ant')
        a.muscle('piriformis', op=0.55)
        A = lambda x, y: a.P([x, y, 0])
        C = A(-0.060, 0.893)                       # where the roots meet, at the lower border of piriformis
        roots = {'L4': [A(-0.022, 1.004), A(-0.030, 0.985), A(-0.036, 0.962)], 'L5': [A(-0.024, 0.974), A(-0.032, 0.966), A(-0.036, 0.962)]}
        for r in roots.values(): nerve(f, r, 5, smooth=True)
        nerve(f, [A(-0.036, 0.962), A(-0.042, 0.940), A(-0.050, 0.915), C], 7, smooth=True)                 # lumbosacral trunk
        for n, (x, y) in zip((1, 2, 3, 4), ((-0.022, 0.934), (-0.0185, 0.908), (-0.016, 0.889), (-0.013, 0.878))):
            nerve(f, [A(x, y), A((x - 0.060) / 2, (y + 0.893) / 2 - 0.004), C], 5 if n < 4 else 3, smooth=True)
            f.text(A(x, y)[0] + 26, A(x, y)[1] + 5, f'S{n}', 14, '#8a6a10', 'start', '700')
        f.text(A(-0.022, 1.004)[0] + 14, A(-0.022, 1.004)[1] + 4, 'L4', 14, '#8a6a10', 'start', '700')
        f.text(A(-0.024, 0.974)[0] + 30, A(-0.024, 0.974)[1] + 6, 'L5', 14, '#8a6a10', 'start', '700')
        nerve(f, [A(-0.046, 0.930), A(-0.066, 0.934), A(-0.090, 0.930), A(-0.108, 0.915)], 4, smooth=True)   # superior gluteal, above piriformis
        nerve(f, [C, A(-0.074, 0.880), A(-0.092, 0.876)], 3.5, smooth=True)                                   # inferior gluteal
        nerve(f, [C, A(-0.070, 0.868), A(-0.080, 0.835), A(-0.086, 0.790), A(-0.088, 0.750)], 9, smooth=True)  # sciatic
        nerve(f, [C, A(-0.062, 0.865), A(-0.066, 0.830), A(-0.068, 0.790), A(-0.068, 0.750)], 3, dash='7 5', smooth=True)   # posterior femoral cutaneous
        nerve(f, [A(-0.030, 0.893), A(-0.044, 0.876), A(-0.049, 0.864), A(-0.042, 0.850), A(-0.030, 0.838), A(-0.018, 0.832)], 4, smooth=True)   # pudendal
        f.end()
        for n, at in ((1, A(-0.040, 0.950)), (2, A(-0.036, 0.916)), (3, A(-0.096, 0.932)), (4, A(-0.090, 0.870)), (5, A(-0.096, 0.815)), (6, A(-0.040, 0.845))):
            f.step(at[0], at[1], n)
        label(f, 50, 200, 'Piriformis', '梨状肌', COLOR['piriformis'], 'start', 14, to=A(-0.104, 0.878))
        cols(f, 830, 250, 150, [('Ala of the sacrum', '骶骨翼', A(-0.046, 0.958)),
                               ('Anterior sacral foramina', '骶前孔', A(-0.0185, 0.908)),
                               ('Ischial spine', '坐骨棘', A(-0.047, 0.866)),
                               ('Pubic symphysis', '耻骨联合', A(-0.002, 0.845))], size=14)
        label(f, 50, 290, 'Posterior femoral cutaneous nerve (dashed)', '股后皮神经（虚线）', '#8a6a10', 'start', 13)
        yy = step_cards(f, 1090, 150, [
            ('Lumbosacral trunk: part of the L4 and all of the L5 ventral ramus join and cross the ala of the sacrum into the pelvis.',
             '腰骶干：L4 前支的一部分与 L5 前支合并，越过骶骨翼进入盆腔。'),
            ('The S1–S4 ventral rami leave the anterior sacral foramina and join the trunk on the front of piriformis.',
             'S1–S4 前支出骶前孔，在梨状肌前面与腰骶干汇合。'),
            ('Superior gluteal nerve (L4–S1) leaves through the greater sciatic foramen above piriformis.',
             '臀上神经（L4–S1）经坐骨大孔、梨状肌上方出盆。'),
            ('Inferior gluteal nerve (L5–S2) leaves below piriformis and enters gluteus maximus.',
             '臀下神经（L5–S2）经梨状肌下方出盆，进入臀大肌。'),
            ('Sciatic nerve (L4–S3) leaves below piriformis; the posterior femoral cutaneous nerve (S1–S3) runs beside it.',
             '坐骨神经（L4–S3）经梨状肌下方出盆；股后皮神经（S1–S3）与其伴行。'),
            ('Pudendal nerve (S2–S4) leaves below piriformis, hooks around the sacrospinous ligament at the ischial spine and re-enters through the lesser sciatic foramen.',
             '阴部神经（S2–S4）经梨状肌下方出盆，在坐骨棘处绕过骶棘韧带，再经坐骨小孔回到会阴。')], w=560)
        note(f, 1090, yy + 16, ['L and S here name spinal nerve segments, not vertebrae.'], ['这里的 L、S 指脊神经节段，不是椎骨。'])
        f.save('骶丛在盆壁上的走行')

    @fig('09')
    def posterior_nerves():
        f = Fig('09', 1700, 1100, 'Posterior nerves of the sacroiliac region: dorsal rami and cluneal nerves', '骶髂区后方的神经：后支与臀皮神经')
        K = 3500
        p = Stage(f, 'post', 0.0, -0.915, 560, 590, K)
        clip_begin(f, 30, 120, 1060, 900)
        skin = [p.P([x, y, 0]) for x, y in ((0.0, 1.04), (0.13, 1.03), (0.155, 0.96), (0.16, 0.88), (0.14, 0.80), (0.07, 0.78), (0.0, 0.80),
                                           (-0.07, 0.78), (-0.14, 0.80), (-0.16, 0.88), (-0.155, 0.96), (-0.13, 1.03))]
        f.path(blob(skin, 0.4), '#b7ab95', 1.6, '#f7efe2', rough=False)
        pelvis(p, op=0.8); foramina(p, f)
        P3 = lambda x, y: p.P([x, y, -0.08])
        # body left (image left): the nerves
        band2(f, [P3(0.043, 0.953), P3(0.049, 0.950)], [P3(0.026, 0.893), P3(0.034, 0.890)], '#b0572f', op=0.7)      # long posterior SI ligament
        for (x, y), ey in zip(((0.022, 0.934), (0.0185, 0.908), (0.016, 0.889)), (0.925, 0.900, 0.872)):
            nerve(f, [P3(x, y), P3(0.036, y - 0.006), P3(0.060, ey - 0.004), P3(0.095, ey - 0.020)], 3, smooth=True)   # lateral branches → middle cluneal
        nerve(f, [P3(0.030, 0.928), P3(0.034, 0.915), P3(0.032, 0.900), P3(0.027, 0.886)], 2.4, smooth=True)          # loops joining the branches
        for k, x in enumerate((0.066, 0.076, 0.086)):                                                                 # superior cluneal over the crest
            nerve(f, [P3(x - 0.018, 1.035), P3(x - 0.004, 1.012), P3(x + 0.008, 0.985), P3(x + 0.022 + k * 0.004, 0.955)], 3, smooth=True)
        nerve(f, [P3(0.060, 0.800), P3(0.050, 0.812), P3(0.040, 0.820)], 3, dash='6 5', smooth=True)                 # inferior cluneal (from PFCN)
        # body right (image right): where the pain is felt
        q = P3(-0.046, 0.955); f.circle(q[0], q[1], 6, '#324c44', '#fff', 2)
        fa = [P3(-0.030, 0.948), P3(-0.044, 0.946), P3(-0.050, 0.925), P3(-0.047, 0.895), P3(-0.036, 0.884), P3(-0.026, 0.900), P3(-0.024, 0.930)]
        f.path(blob(fa, 0.45), '#c0392b', 2, '#f2c1ba', dash='7 5', rough=False, op=0.8)
        f.end()
        for n, at in ((1, P3(0.010, 0.921)), (2, P3(0.046, 0.905)), (3, P3(0.108, 0.892)), (4, P3(0.060, 1.045)), (5, P3(0.070, 0.795))):
            f.step(at[0], at[1], n)
        label(f, 60, 930, 'Long posterior sacroiliac ligament', '骶髂后长韧带', '#b0572f', 'start', 13, to=P3(0.031, 0.897))
        label(f, 790, 370, 'Posterior superior iliac spine', '髂后上棘', GREY, 'start', 14, to=P3(-0.046, 0.955))
        label(f, 760, 930, 'Usual area of sacroiliac joint pain', '骶髂关节痛的常见部位', '#a3271a', 'start', 14, to=P3(-0.040, 0.910))
        yy = step_cards(f, 1120, 150, [
            ('Dorsal rami of S1–S3 leave the posterior sacral foramina; their lateral branches form loops on the back of the sacrum.',
             'S1–S3 后支出骶后孔，其外侧支在骶骨背面连成袢。'),
            ('Twigs from these loops, with the L5 dorsal ramus, supply the posterior sacroiliac ligaments and the joint (reports range from L5 to S4).',
             '袢上的小支与 L5 后支一起支配骶髂后韧带和关节（报道范围 L5–S4）。'),
            ('Middle cluneal nerves pass under or over the long posterior sacroiliac ligament, below the PSIS, to the skin of the medial buttock.',
             '臀中皮神经在髂后上棘下方从骶髂后长韧带深面或浅面穿出，分布于臀内侧皮肤。'),
            ('Superior cluneal nerves (lumbar dorsal rami) pierce the thoracolumbar fascia and cross the iliac crest to the upper buttock.',
             '臀上皮神经（腰神经后支）穿出胸腰筋膜，越过髂嵴到臀上部。'),
            ('Inferior cluneal nerves come from the posterior femoral cutaneous nerve and curl up around the lower edge of gluteus maximus.',
             '臀下皮神经来自股后皮神经，绕臀大肌下缘上行。')], w=540)
        note(f, 1120, yy + 14, ['The front of the joint also receives ventral ramus branches (L4–L5).'],
             ['关节前部还接受 L4–L5 前支的分支。'])
        f.save('骶髂区后方的神经')
