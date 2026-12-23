# ポップなイラストのロゴを作る

[English](pop-logo.md) | **日本語**

色のついたキャラやステッカー風のロゴは、画像モデルに描かせる。LLM が書く SVG は、単純な線画のマークなら使えるが、キャラを描くと丸を重ねただけの、いかにも機械っぽい絵になる。

ここでは Google Flow の無料枠で、このリポのロゴを作る。Flow の手順は、2026-12-24 に読んだ公式ヘルプ ([画像](https://support.google.com/flow/answer/16729550?hl=en)、[プロジェクト](https://support.google.com/flow/answer/16935308?hl=en)、[透かし](https://support.google.com/flow/answer/16353333?hl=en)) から起こした。ログインしての通し確認はしていないので、ボタンの位置は違うかもしれない。ボタン名は英語表示のもの。

## 1. 変な題材を決める

「笑っている猫」では、誰が作っても同じロゴになる。1 体のキャラに、プロジェクトの中身が伝わる、少し変なことを 1 つだけさせる。

このリポなら **クレヨンをくわえた不機嫌なハト。しっぽは抜けた電源コード**。サービスのコンセントは抜けたのに、かまわず描いている。

## 2. Flow を準備する

1. [flow.google.com](https://flow.google.com/) を開いて Google アカウントでログインする。
2. プロフィール画像のメニューで **Visible watermarking** をオフにする。不可視の SynthID は必ず残る。
3. **+ New project** を押す。
4. プロンプト欄でモデル名を押し、**Image** を選ぶ。モデルは **Nano Banana 2.1**、比率は選べれば正方形、1 回に出す枚数は複数にする。

ラフは 2.1 で出す。プランなしでも 400 枚/日まで使える。20 枚/日しかない Nano Banana 3 は、仕上げと背景削除に取っておく。

## 3. ラフを出す

線や色が好みの画像が 2〜3 枚あれば、プロンプト欄にドラッグする。昔のパッケージ、マッチ箱のラベル、自分の落書きなど。画風は言葉より画像のほうがよく伝わる。存命の作家の作品や、他人のキャラは使わない。

次を貼る。プロンプトは英語のほうが安定する。

```text
A logo illustration of a grumpy, slightly overweight pigeon in side view, holding one short fat crayon crosswise in its beak. Its tail is a power cord that curls once and ends in an unplugged two-pin plug.

Style: 1980s Japanese candy sticker, screen printed. Uneven brush-pen outline that swells and thins. Flat colour only, with the colour slightly out of register with the outline.
Colours: outline #1F1B3A, body #5BB8E8, crayon #F2452D, plug #FFC21A. No other colours.
Composition: the whole character, one bold silhouette, a bit lopsided, centred with a wide margin on a plain white background. Must still read at 32 px, so few details.
Expression: one small half-closed eye, unimpressed.

Avoid: gradients, glow, highlights, shading, 3D, perfect symmetry, big sparkling eyes, blush, smile, floating stars or dots, circular badge, text.
```

次に `Style:` の行だけ差し替えて、もう一度出す。同じ絵の微差ではなく、方向の違いを比べるため。

昭和のマッチ箱ラベル風:

```text
Style: worn Showa-era matchbox label, two-pass letterpress, thick wobbly outline, ink slightly uneven inside the flat areas.
```

切り絵風:

```text
Style: cut-paper collage, shapes cut by hand with scissors, slightly crooked edges, no outline, flat colour.
```

20〜40 枚出して 1 枚に絞る。説明しないと分からない絵と、プロジェクト名を変えても通用する絵は捨てる。

## 4. 仕上げる

1. 選んだ絵にカーソルを乗せ、**More > Add to prompt** を押す。
2. モデルを **Nano Banana 3** に替える。
3. 1 回に 1 か所だけ直す。

クレヨンだけ太くする:

```text
Keep the drawing exactly as it is. Only make the crayon 30% thicker.
```

羽の細かい線だけ消す:

```text
Keep the drawing exactly as it is. Remove the small feather lines on the wing.
```

色を直すときは、画像を開いて場所を選び、**Color** に HEX を入れる。前の版は **History** に残る。

## 5. 背景を透過にして書き出す

1. 完成した画像を開き、キャラを選ぶ。
2. **Extract > Remove background > Done** の順に押す。Nano Banana 3 を 1 枚分使う。
3. できた画像にカーソルを乗せ、**More > Download** を押す。無料なら 2K まで拡大できる。

## 6. 確認してサイズを揃える

```bash
scripts/finish_logo.sh ~/Downloads/pigeon.png out/logo
open out/logo-preview.png
```

ImageMagick が要る。背景が本当に透過しているかを調べ、市松模様が描いてあるだけの偽物なら止まる。通れば余白を整え、1024、512、256、64、32px の画像と、白背景と GitHub のダーク背景に並べた確認用画像を書き出す。

32px で何の絵か分からなければ、手順 4 に戻って線を減らす。ダーク背景で輪郭が消えるなら、手順 4 で白フチを付ける。

```text
Keep the drawing exactly as it is. Add an even, thick white sticker border around the whole silhouette, on a plain light grey background.
```

## 使う前に

- 完成したロゴを画像検索にかけ、既存のロゴに似ていないか確かめる。
- 何年も使う看板のロゴなら、できた絵を指示書にして、清書はイラストレーターに頼む。
