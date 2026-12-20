# ja-python-epub-checker

## Overview

By Python, with XSD, ePub checker.

*Public Domain.*

*Java is not needed.*

*"Python3-tk" is needed.*

*Japanese Only.*

By .jar of "Trang" of "RELAX NG", from .rnc to .xsd.

---

## 概要

　PythonによるXSDによる電子書籍(ePub)チェッカーです。

　*パブリック ドメインです。*

　*Javaは不要です。*

　*「Python3-tk」が必要です。*

　*日本語表記です。*

　RELAX NGのTrangの.jarで、.rncから.xsdへ変換しました。

　HTMLエスケープし忘れもチェックできます。

## 使い方

　JaEPubChecker.pyファイルと全ての.xsdファイルを同じディレクトリに置いて、Linux Mintの場合は「端末」アプリケーションで、そのディレクトリにcdコマンドで移動してから「python3 JaEPubChecker.py」というコマンドで実行します。

　すると、画面が表示されるので、ボタンを押して1つ以上の.epubファイルを選択してから、別のボタンを押してチェックします。

　警告は「端末」アプリケーションに標準出力されます。

　エラーは画面に表示されます。

 ## エラー一覧

　電子書籍(ePub)内のファイルの名前が255バイトを超過する場合はエラーを画面に表示します。(※Linux Mintでエラーに成るようなのでテストできていません。)

　電子書籍(ePub)内のファイルの名前に半角コロン(:)などのePubで禁止の文字が存在する場合はエラーを画面に表示します。

　電子書籍(ePub)内のファイルのパスが65535バイトを超過する場合はエラーを画面に表示します。(※テストできていません。)

　電子書籍(ePub)内の最初がmimetypeファイルではない場合はエラーを画面に表示します。

　mimetypeファイルの内容がapplication/epub+zipではない場合はエラーを画面に表示します。

　電子書籍(ePub)内にMETA-INF/container.xmlが無い場合はエラーを画面に表示します。

　META-INF/container.xmlがePub3の.xsdに反する場合はエラーを画面に表示します。(※英語で表示されます。)

　META-INF/container.xmlで指定されているopfが無い場合はエラーを画面に表示します。

　opfがePub3の.xsdに反する場合はエラーを画面に表示します。(※英語で表示されます。)

　.xhtml、.png、.jpeg、.gif、.svg、.mp3、.cssファイルの、opfのitem要素タグのmedia-type属性値が誤っている場合はエラーを画面に表示します。

　電子書籍(ePub)内のファイルがopfのitem要素タグのhref属性で指定されていない場合はエラーを画面に表示します。

　opfにproperties属性値がnavのitem要素タグが無い場合はエラーを画面に表示します。

　opfにproperties属性値がnavのitem要素タグが複数存在する場合はエラーを画面に表示します。

　opfで指定されているePub navigation documentが無い場合はエラーを画面に表示します。

　opfで、itemref要素タグのidref属性値で指定のidが、item要素タグのid属性値に無い場合はエラーを画面に表示します。

　ePub navigation documentが「旧HTML5」、「現Living Standard」の「XML Syntax」、「XML構文」の.xsdファイルと、ePub3のnavigation documentの.xsdファイルに反する場合はエラーを画面に表示します。(※英語で表示されます。<と&がHTMLエスケープされていない場合も、ここでエラーが英語で画面に表示されます。)

　ePub navigation documentで、残りの"、'、>がHTMLエスケープされていない場合はエラーを画面に表示します。

　ePub navigation documentで、epub:type属性がtocのnav要素タグが無い場合はエラーを画面に表示します。

　ePub navigation documentで、epub:type属性がtocのnav要素タグが複数存在する場合はエラーを画面に表示します。

　ePub navigation document内のxxx.xhtml#id形式のリンク先のURIが電子書籍(ePub)内に存在しない場合はエラーを画面に表示します。

　ePub navigation document内のxxx.xhtml#id形式のリンク先のIDがリンク先の.xhtmlファイル内に存在しない場合はエラーを画面に表示します。

　ePub navigation document内のxxx.xhtml#id形式のリンク先のIDがリンク先の.xhtmlファイル内に複数存在する場合はエラーを画面に表示します。

　ePub navigation document以外の.xhtmlファイルが「旧HTML5」、「現Living Standard」の「XML Syntax」、「XML構文」の.xsdファイルに反する場合はエラーを画面に表示します。(※英語で表示されます。<と&がHTMLエスケープされていない場合も、ここでエラーが英語で画面に表示されます。)

　ePub navigation document以外の.xhtmlファイルで、残りの"、'、>がHTMLエスケープされていない場合はエラーを画面に表示します。

　その他のエラーの場合は、エラーを画面に表示します。

## 警告一覧


　電子書籍(ePub)内に拡張子が.xht、.html、.htmのファイルが存在する場合は警告を標準出力します。

　META-INF/container.xmlにopfの指定が複数存在する場合は警告を標準出力します。

　opfのdc:date要素タグの内容がISO 8601形式ではない場合は警告を標準出力します。

　opfのitem要素タグのhref属性値で指定されているファイルが無い場合は警告を標準出力します。

　opfで、.xhtmlの、item要素タグのid属性値が、itemref要素タグのidref属性値で指定されていない場合は警告を標準出力します。

　ePub navigation document内のリンク先のURIがxxx.xhtml#id形式ではない場合は警告を標準出力します。
