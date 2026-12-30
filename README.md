# 观复三问 · Guanfu Sanwen

八字、六爻、三个现实问题，加一句《道德经》。一个给 AI 助手用的技能。

BaZi, the I Ching, three real-life questions and a line from the *Tao Te Ching*. A skill for AI assistants.

[中文](#中文) · [English](#english)

## 中文

> 星辰大海，可以构筑美丽的画面。太阳系的行星循环往复，我们才知道太阳每日必将升起，花儿开放在严冬之后。大自然的一切都遵循它的规律，我们只是大自然的一部分。
>
> 通过这个技能，你可以更接近大自然，去看看你在生命周期上的位置。
>
> 同时，要相信人。人定胜天，心能转境。作为人类，我们更要积极地修炼自己，调整好我们的心境。

名字出自《道德经》第十六章：“万物并作，吾以观复。”万物一起生长，我从中看它们循环往复。

这里的“人定胜天”取传统的用法：人可以努力改变自己的处境。它不是说要征服自然。

### 它怎么工作

1. **八字**看长期背景，自动换算真太阳时和夏令时。
2. **三个问题**问你的现状、底线和过去。其中一问是盲测：给你三个年份，你先说哪年变动最大，再对照命盘选的那一年。
3. **六爻**只看眼前这一件事，一件事只起一次卦。
4. **现实数据**决定概率。命盘和卦合起来最多调整 5 个百分点。
5. **《道德经》和《庄子》**按卦里的处境选一句原文，配白话和“勿误读”，帮你调整心态。
6. **预测卡**写下概率和到期日。到期后回来打分，看它到底准不准。

可以问：流年、工作、财运、投资习惯、感情、适合做什么、副业创业、个人品牌、孩子的工作和感情、学业。

### 不想安装？

打开 [taotao.se/guanfu](https://taotao.se/guanfu/) 就能用，手机也可以，不用注册。

### 安装

- **Claude：** 下载 [`guanfu-sanwen.skill`](guanfu-sanwen.skill)，在 Claude 的技能设置里上传。
- **Claude Code：** 把 `skills/guanfu-sanwen` 文件夹复制到 `~/.claude/skills/`。

需要能运行 Python 3.9 以上的环境，不用另装依赖。

### 使用

直接说：“帮我测一下，2027 年 6 月前能不能换到新工作？”

然后告诉它出生日期、时间、地点和性别。不知道时辰也可以。出生信息属于个人隐私，替别人问之前，请先得到对方同意。

### 请先知道

- 八字和六爻没有可靠的科学证据。请把它当作一面镜子，不要用它代替判断。
- 不荐股，不测健康、寿命和官司，不卖化解。
- 排盘程序测试过：300 个随机生辰与另一个开源引擎对照，299 个一致；余下一个是节气的时区算法不同。这只说明盘排得对，不说明预测准。
- 心里很难受的时候，请先找信任的人或专业人士聊聊。

## English

> The stars and the sea make a beautiful picture. The planets keep returning on their paths, and so we know that the sun will rise each day and that flowers open after a hard winter. Everything in nature follows its own rhythm, and we are only one part of it.
>
> With this skill you can come a little closer to nature and look at where you stand in the cycle of your life.
>
> And have faith in people. Our own effort can change our fate, and the mind can change how we meet our circumstances. As human beings we should keep working on ourselves and tend to our state of mind.

The name comes from chapter 16 of the *Tao Te Ching*: all things rise together, and I watch them return. *Guanfu* means "watching the return"; *sanwen* means "three questions".

### How it works

1. **BaZi** (the Four Pillars, from your birth date and time) gives the long-term background. True solar time and daylight saving are handled for you.
2. **Three questions** ask about your situation, your limits and your past. One is a blind test: you get three years and say which changed your life most, then compare it with the year the chart picked.
3. **Liu Yao** (a six-line I Ching reading) looks at the one matter in front of you. One question, one cast.
4. **Real-world data** sets the probability. The chart and the cast together may move it by 5 percentage points at most.
5. **The *Tao Te Ching* and *Zhuangzi*** supply one line that fits your situation, with a plain explanation and a note on how it is often misread.
6. **A prediction card** records the probability and a due date, so you can come back and score it.

You can ask about the year ahead, work, money, investing habits, love, what suits you, a side business, a personal brand, your grown children, or studies.

### No install

Open [taotao.se/guanfu](https://taotao.se/guanfu/). It works on a phone, with no sign-up.

### Install

- **Claude:** download [`guanfu-sanwen.skill`](guanfu-sanwen.skill) and upload it in Claude's skill settings.
- **Claude Code:** copy `skills/guanfu-sanwen` into `~/.claude/skills/`.

It needs an environment that can run Python 3.9 or later. There is nothing else to install. The instructions are written in Chinese, but you can ask and get answers in English.

### Use

Say: "Can you do a reading on whether I'll find a new job before June 2027?"

Then give your birth date, time, place and sex. An unknown birth time is fine. Birth details are personal, so ask people before you use theirs.

### Please know

- There is no reliable scientific evidence for BaZi or Liu Yao. Use this as a mirror, and make your own decisions.
- It gives no stock tips, no readings on health, lifespan or lawsuits, and sells no remedies.
- The charts were tested: 299 of 300 random births matched another open-source engine, and the last one differed in how solar terms are converted between time zones. That shows the charts are drawn correctly. It says nothing about whether predictions come true.
- If you are going through something very hard, please talk to someone you trust or a professional first.

## 来源 · Credits

- 历法计算 / Calendar: [lunar_python](https://github.com/6tail/lunar-python) by 6tail, MIT（已随技能附带 / bundled）
- 《道德经》对照两份通行本电子文本，《庄子》对照一份。原文属公有领域，白话和注解为本项目所写。
  The *Tao Te Ching* lines were checked against two digital copies of the received text, the *Zhuangzi* lines against one. The originals are in the public domain; the explanations are ours.
- 由 Claude 协助编写。Built with the help of Claude. Not affiliated with Anthropic.

## 许可 · License

[PolyForm Noncommercial 1.0.0](LICENSE.md)

可以免费使用、修改和转发，但不能商用。转发时请保留 `NOTICE` 里的署名。想商用，请先开一个 issue 联系我。随附的 lunar_python 仍按它自己的 MIT 许可。

Free to use, change and share for any noncommercial purpose. Keep the notice in `NOTICE` when you pass it on. For commercial use, please open an issue first. The bundled lunar_python stays under its own MIT license.
