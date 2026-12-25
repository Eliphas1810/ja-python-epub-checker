from lxml import etree
import tkinter
from tkinter import filedialog
from tkinter import messagebox
import os
import re
import zipfile


root = tkinter.Tk()
root.geometry("800x300")
root.title("電子書籍(ePub)チェッカー")

epub_string_var = tkinter.StringVar()
epub_string_var.set("")

epub_label = tkinter.Label(root, textvariable=epub_string_var)
epub_label.place(x=10, y=40)


epub_path_list = ()


# 電子書籍(ePub)ファイル選択ボタンが押された時の処理
def select_epub():
    try:
        global epub_path_list
        epub_path_list = filedialog.askopenfilename(title="電子書籍(ePub)ファイル選択", initialdir=os.path.expanduser("~"), multiple=True, filetypes=[("電子書籍(ePub)", ".epub")])
        epub_string_var.set(" ".join(epub_path_list))
    except Exception as exception:
        messagebox.showerror(exception.__class__.__name__, str(exception))
        raise

epub_select_button = tkinter.Button(root, text="電子書籍(ePub)ファイル選択", command=select_epub)
epub_select_button.place(x=10, y=10)

message_string_var = tkinter.StringVar()
message_string_var.set("")

message_label = tkinter.Label(root, textvariable=message_string_var)
message_label.place(x=10, y=120)

current_epub_string_var = tkinter.StringVar()
current_epub_string_var.set("")

current_epub_label = tkinter.Label(root, textvariable=current_epub_string_var)
current_epub_label.place(x=10, y=160)

current_file_string_var = tkinter.StringVar()
current_file_string_var.set("")

current_file_label = tkinter.Label(root, textvariable=current_file_string_var)
current_file_label.place(x=10, y=200)

current_line_string_var = tkinter.StringVar()
current_line_string_var.set("")

current_line_label = tkinter.Label(root, textvariable=current_line_string_var)
current_line_label.place(x=10, y=240)


# 電子書籍(ePub)チェックボタンが押された時の処理
def check_epub():
    current_epub = ""
    current_file = ""
    try:

        if len(epub_path_list) == 0:
            message_string_var.set("NG: 電子書籍(ePub)ファイルを選択してください。")
            current_epub_string_var.set("")
            current_file_string_var.set("")
            current_line_string_var.set("")
            return

        for epub_path in epub_path_list:
            current_epub = epub_path

            if os.path.exists(epub_path) is False:
                message_string_var.set("NG: 電子書籍(ePub)ファイルを選択し直してください。")
                current_epub_string_var.set(current_epub)
                current_file_string_var.set("")
                current_line_string_var.set("")
                return


        # 電子書籍(ePub)内の.xhtmlのXSD
        #
        epub_xhtml_xsd = ""
        with open(os.path.join(os.getcwd(), "epub-xhtml5.xsd"), "r", encoding="utf-8") as file:
            epub_xhtml_xsd = file.read().encode("utf-8")

        epub_xhtml_parser = etree.XMLParser(schema = etree.XMLSchema(etree.XML(epub_xhtml_xsd)))


        # META-INF/container.xmlのXSD
        #
        epub_container_xsd = ""
        with open(os.path.join(os.getcwd(), "epub-container.xsd"), "r", encoding="utf-8") as file:
            epub_container_xsd = file.read().encode("utf-8")

        epub_container_parser = etree.XMLParser(schema = etree.XMLSchema(etree.XML(epub_container_xsd)))


        # opfのXSD
        #
        epub_opf_xsd = ""
        with open(os.path.join(os.getcwd(), "epub-opf.xsd"), "r", encoding="utf-8") as file:
            epub_opf_xsd = file.read().encode("utf-8")

        epub_opf_parser = etree.XMLParser(schema = etree.XMLSchema(etree.XML(epub_opf_xsd)))


        # navのXSD
        #
        # ePubのnavigation document xhtmlのXSD
        #
        epub_nav_xsd = ""
        with open(os.path.join(os.getcwd(), "epub-nav.xsd"), "r", encoding="utf-8") as file:
            epub_nav_xsd = file.read().encode("utf-8")

        epub_nav_parser = etree.XMLParser(schema = etree.XMLSchema(etree.XML(epub_nav_xsd)))


        for epub_path in epub_path_list:
            current_epub = epub_path

            # .epubファイルを展開
            # zip展開
            with zipfile.ZipFile(epub_path) as zip_file:

                zip_file_namelist = zip_file.namelist()


                for epub_zip_path in zip_file_namelist:
                    current_file = epub_zip_path

                    epub_zip_file_name = os.path.basename(epub_zip_path)
                    epub_zip_file_name_size = len(epub_zip_file_name.encode("utf-8"))
                    if 256 <= epub_zip_file_name_size:
                        message_string_var.set("NG: 電子書籍(ePub)であるzipファイル内のファイル名のUTF-8での長さが255バイトを超過しています。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set(epub_zip_file_name + ": UTF-8で" + str(epub_zip_file_name_size) + "バイト")
                        return

                    epub_zip_file_name_without_extension = re.sub("\\.[^\\.]*$", "", epub_zip_file_name)

                    epub_file_name_ng_word_re_list = [
                        '"',
                        "\\*",
                        "\\.",
                        "\\:",
                        "\\<",
                        "\\>",
                        "\\?",
                        "\\\\",
                        "\\|",
                        "\\u007f",
                        "[\\u0000-\\u001f]",
                        "[\\u0080-\\u009f]",
                        "[\\ue000-\\uf8ff]",
                        "[\\ufdd0-\\ufdef]",
                        "[\\ufff0-\\uffff]"
                    ]
                    for epub_file_name_ng_word_re in epub_file_name_ng_word_re_list:
                        if re.search(epub_file_name_ng_word_re, epub_zip_file_name_without_extension) != None:
                            message_string_var.set("NG: 電子書籍(ePub)であるzipファイル内のファイル名に禁止の文字が使用されています。")
                            current_epub_string_var.set(current_epub)
                            current_file_string_var.set(current_file)
                            current_line_string_var.set(epub_file_name_ng_word_re)
                            return

                    epub_zip_path_size = len(epub_zip_path.encode("utf-8"))
                    if 65536 <= epub_zip_path_size:
                        message_string_var.set("NG: 電子書籍(ePub)であるzipファイル内のパスのUTF-8での長さが65535バイトを超過しています。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set("UTF-8で" + str(epub_zip_path_size) + "バイト")
                        return


                    if re.match("^.+\\.[xX][hH][tT]$|^.+\\.[hH][tT][mM][lL]?$", epub_zip_path) != None:
                        print("")
                        print("WARNING: 電子書籍(ePub)であるzipファイル内に拡張子が推奨の.xhtmlではない(X)HTMLファイルが存在します。")
                        print(current_epub)
                        print(current_file)


                # mimetypeファイルをチェック

                current_file = zip_file_namelist[0]

                if re.match("^/?mimetype$", zip_file_namelist[0]) is None:
                    message_string_var.set("NG: 電子書籍(ePub)内の最初がmimetypeファイルではありません。")
                    current_epub_string_var.set(current_epub)
                    current_file_string_var.set(current_file)
                    current_line_string_var.set("")
                    return

                mimetype = ""
                with zip_file.open(zip_file_namelist[0]) as file:
                    mimetype_bytes = file.read()
                    mimetype = mimetype_bytes.decode("utf-8")

                if mimetype != "application/epub+zip":
                    message_string_var.set("NG: mimetypeファイルの内容がapplication/epub+zipではありません。")
                    current_epub_string_var.set(current_epub)
                    current_file_string_var.set(current_file)
                    current_line_string_var.set(mimetype)
                    return


                # META-INF/container.xmlをチェック

                container_xml_path = ""
                if "META-INF/container.xml" in zip_file_namelist:
                    container_xml_path = "META-INF/container.xml"
                elif "/META-INF/container.xml" in zip_file_namelist:
                    container_xml_path = "/META-INF/container.xml"
                else:
                    message_string_var.set("NG: 電子書籍(ePub)内にMETA-INF/container.xmlが無いです。")
                    current_epub_string_var.set(current_epub)
                    current_file_string_var.set("")
                    current_line_string_var.set("")
                    return

                current_file = container_xml_path

                container_xml = ""
                with zip_file.open(container_xml_path) as file:
                    container_xml_bytes = file.read()
                    container_xml = container_xml_bytes.decode("utf-8")

                epub_container_dom = etree.fromstring(container_xml.encode("utf-8"), epub_container_parser)

                rootfile_list = epub_container_dom.xpath("//container:rootfile", namespaces={"container": "urn:oasis:names:tc:opendocument:xmlns:container"})

                opf_path_list = []
                for rootfile in rootfile_list:
                    opf_path_list.append(rootfile.attrib["full-path"])

                if 2 <= len(opf_path_list):
                    print("")
                    print(current_epub)
                    print(current_file)
                    print("WARNING: META-INF/container.xmlのrootfile要素タグのfull-path属性によるopfの指定が複数存在します。エラーの可能性が有ります。")


                for opf_path in opf_path_list:
                    current_file = opf_path

                    if (opf_path in zip_file_namelist) is False and (("/" + opf_path) in zip_file_namelist) is False:
                        message_string_var.set("NG: META-INF/container.xmlで指定されているopfが存在しません。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set("")
                        return

                    opf_xml = ""
                    with zip_file.open(opf_path) as file:
                        opf_xml_bytes = file.read()
                        opf_xml = opf_xml_bytes.decode("utf-8")

                    opf_dom = etree.fromstring(opf_xml.encode("utf-8"), epub_opf_parser)


                    # dc:date要素タグは0以上
                    #
                    dc_date_list = opf_dom.xpath("//dc:date", namespaces={"dc": "http://purl.org/dc/elements/1.1/"})
                    for dc_date in dc_date_list:
                        dc_date_text = dc_date.text
                        if re.match("^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}([\\.,][0-9]{1,3})?Z$|^[0-9]{4}[0-9]{2}[0-9]{2}T[0-9]{2}[0-9]{2}[0-9]{2}([\\.,][0-9]{1,3})?Z$|^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}([\\.,][0-9]{1,3})?[+-][0-9]{2}:[0-9]{2}$|^[0-9]{4}[0-9]{2}[0-9]{2}T[0-9]{2}[0-9]{2}[0-9]{2}([\\.,][0-9]{1,3})?[+-][0-9]{2}[0-9]{2}$", dc_date_text) is None:
                            print("")
                            print(current_epub)
                            print(current_file)
                            print("WARNING: opfのdc:date要素タグの内容がISO 8601形式ではありません。エラーの可能性が有ります。")
                            print(dc_date_text)


                    opf_item_href_list = []
                    content_document_opf_item_id_list = []
                    item_list = opf_dom.xpath("//opf:item", namespaces={"opf": "http://www.idpf.org/2007/opf"})
                    for item in item_list:
                        uri = item.attrib["href"]
                        mime_type = item.attrib["media-type"]
                        item_id = item.attrib["id"]

                        opf_item_href_list.append(uri)


                        if (uri in zip_file_namelist) is False and (("/" + uri) in zip_file_namelist) is False:
                            print("")
                            print(current_epub)
                            print(current_file)
                            print("WARNING: opfのitem要素タグのhrefに指定のファイルが電子書籍(ePub)であるzipファイル内に無いです。エラーの可能性が有ります。")
                            print(uri)


                        if re.match("^.+\\.[xX][hH][tT]([mM][lL])?$|^.+\\.[hH][tT][mM][lL]?$", uri) != None:
                            if mime_type != "application/xhtml+xml":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "application/xhtml+xml: " + mime_type)
                                return

                            else:
                                content_document_opf_item_id_list.append(item_id)

                        elif re.match("^.+\\.[pP][nN][gG]$", uri) != None:
                            if mime_type != "image/png":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "image/png: " + mime_type)
                                return

                        elif re.match("^.+\\.[jJ][pP][eE]?[gG]$", uri) != None:
                            if mime_type != "image/jpeg":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "image/jpeg: " + mime_type)
                                return

                        elif re.match("^.+\\.[gG][iI][fF]$", uri) != None:
                            if mime_type != "image/gif":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "image/gif: " + mime_type)
                                return

                        elif re.match("^.+\\.[sS][vV][gG]$", uri) != None:
                            if mime_type != "image/svg+xml":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "image/svg+xml: " + mime_type)
                                return

                        elif re.match("^.+\\.[mM][pP]3$", uri) != None:
                            if mime_type != "audio/mpeg":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "audio/mpeg: " + mime_type)
                                return

                        elif re.match("^.+\\.[cC][sS][sS]$", uri) != None:
                            if mime_type != "text/css":
                                message_string_var.set("NG: opfのitem要素タグのmedia-type属性値が誤っています。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(uri + ": " + "text/css: " + mime_type)
                                return


                    for zip_file_path in zip_file_namelist:

                        if zip_file_path == "mimetype":
                            continue
                        if zip_file_path == "/mimetype":
                            continue
                        if zip_file_path == "META-INF":
                            continue
                        if zip_file_path == "META-INF/":
                            continue
                        if zip_file_path == "/META-INF":
                            continue
                        if zip_file_path == "/META-INF/":
                            continue
                        if zip_file_path == "META-INF/container.xml":
                            continue
                        if zip_file_path == "/META-INF/container.xml":
                            continue
                        if zip_file_path == opf_path:
                            continue
                        if zip_file_path == "/" + opf_path:
                            continue
                        #
                        # ディレクトリの場合
                        #
                        if re.match("^.+/$", zip_file_path) != None:
                            continue
                        #
                        # 拡張子が無いのでファイルかディレクトリか区別が不可能な場合
                        #
                        if re.match("^[^/\\.]+$|^.*/[^/\\.]+$", zip_file_path) != None:
                            continue

                        if (zip_file_path in opf_item_href_list) is False and (("/" + zip_file_path) in opf_item_href_list) is False:
                            message_string_var.set("NG: 電子書籍(ePub)であるzipファイル内のファイルがopfのitem要素タグのhref属性で指定されていません。")
                            current_epub_string_var.set(current_epub)
                            current_file_string_var.set(current_file)
                            current_line_string_var.set(zip_file_path)
                            return


                    nav_item_list = opf_dom.xpath("//opf:item[@properties='nav']", namespaces={"opf": "http://www.idpf.org/2007/opf"})

                    if len(nav_item_list) == 0:
                        message_string_var.set("NG: opfにproperties属性値がnavのitem要素タグが無いです。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set("")
                        return

                    if 2 <= len(nav_item_list):
                        message_string_var.set("NG: opfにproperties属性値がnavのitem要素タグが複数存在します。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set("")
                        return

                    opf_nav_path = nav_item_list[0].attrib["href"]

                    epub_zip_nav_path = ""
                    if opf_nav_path in zip_file_namelist:
                        epub_zip_nav_path = opf_nav_path
                    elif ("/" + opf_nav_path) in zip_file_namelist:
                        epub_zip_nav_path = "/" + opf_nav_path
                    else:
                        message_string_var.set("NG: opfで指定されているePub navigation documentが無いです。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set(nav)
                        return


                    nav_id = nav_item_list[0].attrib["id"]

                    idref_list = []
                    itemref_list = opf_dom.xpath("//opf:itemref", namespaces={"opf": "http://www.idpf.org/2007/opf"})
                    for itemref in itemref_list:
                        idref = itemref.attrib["idref"]

                        idref_list.append(idref)

                        if (idref in content_document_opf_item_id_list) is False:
                            message_string_var.set("NG: opfで、itemref要素タグのidref属性値で指定のidが、item要素タグのid属性値に無いです。")
                            current_epub_string_var.set(current_epub)
                            current_file_string_var.set(current_file)
                            current_line_string_var.set(idref)
                            return

                    for content_document_opf_item_id in content_document_opf_item_id_list:
                        if (content_document_opf_item_id in idref_list) is False and content_document_opf_item_id != nav_id:
                            print("")
                            print(current_epub)
                            print(current_file)
                            print("WARNING: opfで、item要素タグのid属性値が、itemref要素タグのidref属性値で指定されていません。エラーの可能性が有ります。")
                            print(content_document_opf_item_id)


                    current_file = epub_zip_nav_path

                    nav_xml = ""
                    with zip_file.open(epub_zip_nav_path) as file:
                        nav_xml_bytes = file.read()
                        nav_xml = nav_xml_bytes.decode("utf-8")

                    nav_dom = etree.fromstring(nav_xml.encode("utf-8"), epub_nav_parser)

                    type_toc_nav_list = nav_dom.xpath("//xhtml:nav[@epub:type='toc']", namespaces={"xhtml": "http://www.w3.org/1999/xhtml", "epub": "http://www.idpf.org/2007/ops"})

                    if len(type_toc_nav_list) <= 0:
                        message_string_var.set("NG: epub:type属性がtocのnav要素タグが無いです。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set("")
                        return

                    elif 2 <= len(type_toc_nav_list):
                        message_string_var.set("NG: epub:type属性がtocのnav要素タグが複数存在します。")
                        current_epub_string_var.set(current_epub)
                        current_file_string_var.set(current_file)
                        current_line_string_var.set("")
                        return


                    a_list = nav_dom.xpath("//xhtml:a", namespaces={"xhtml": "http://www.w3.org/1999/xhtml", "epub": "http://www.idpf.org/2007/ops"})

                    link_list = []
                    for a in a_list:
                        link_list.append(a.attrib["href"])

                    for link in link_list:
                        if re.match("^([^#]+\\.x?htm?l?)#([^#]+)$", link) != None:
                            destination_xhtml_path = re.sub("^([^#]+\\.x?htm?l?)#([^#]+)$", "\\1", link)
                            destination_id = re.sub("^([^#]+\\.x?htm?l?)#([^#]+)$", "\\2", link)

                            epub_zip_destination_xhtml_path = ""
                            if destination_xhtml_path in zip_file_namelist:
                                epub_zip_destination_xhtml_path = destination_xhtml_path
                            elif ("/" + destination_xhtml_path) in zip_file_namelist:
                                epub_zip_destination_xhtml_path = "/" + destination_xhtml_path
                            else:
                                message_string_var.set("NG: navigation document内のリンク先のURIが電子書籍(ePub)であるzipファイル内に存在しません。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(destination_xhtml_path)
                                return


                            destination_xhtml = ""
                            with zip_file.open(epub_zip_destination_xhtml_path) as file:
                                destination_xhtml_bytes = file.read()
                                destination_xhtml = destination_xhtml_bytes.decode("utf-8")


                            destination_xhtml_dom = etree.fromstring(destination_xhtml.encode("utf-8"), epub_xhtml_parser)


                            destination_element_list = destination_xhtml_dom.xpath("//xhtml:*[@id='" + destination_id + "']", namespaces={"xhtml": "http://www.w3.org/1999/xhtml", "epub": "http://www.idpf.org/2007/ops"})


                            if len(destination_element_list) <= 0:
                                message_string_var.set("NG: navigation document内のリンク先のIDがリンク先の.xhtmlファイル内に存在しません。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(destination_id + ": " + destination_xhtml_path)
                                return

                            elif 2 <= len(destination_element_list):
                                message_string_var.set("NG: navigation document内のリンク先のIDがリンク先の.xhtmlファイル内に複数存在します。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(destination_id + ": " + destination_xhtml_path)
                                return


                        else:
                            print("")
                            print(current_epub)
                            print(current_file)
                            print("WARNING: navigation document内のリンク先のURIが外部リソースかエラーの可能性が有ります。")
                            print(link)


                for file_name in zip_file_namelist:
                    current_file = file_name


                    # 電子書籍(ePub)内の.xhtml
                    #
                    # nav.xhtmlを含む
                    #
                    if re.match("^.+\\.[xX][hH][tT]([mM][lL])?$|^.+\\.[hH][tT][mM][lL]?$", file_name) != None:

                        xhtml = ""
                        with zip_file.open(file_name) as file:
                            xhtml_bytes = file.read()
                            xhtml = xhtml_bytes.decode("utf-8")

                        # JavaScriptコードを削除
                        # CSSを削除
                        # SVGを削除
                        # MathMLを削除
                        #
                        delete_content_tags = [
                            "script",
                            "style",
                            "svg",
                            "math"
                        ]
                        for delete_content_tag in delete_content_tags:
                            xhtml = re.sub("(<" + delete_content_tag + "[^>]*>).+(</" + delete_content_tag + ">)", "\\1\\2", xhtml, flags=re.DOTALL)

                        # 論理属性をXML形式に置換
                        #
                        # ただし、英文の英単語を誤置換
                        #
                        logic_attributes = [
                            "multiple",
                            "checked",
                            "disabled",
                            "readonly",
                            "required",
                            "inert",
                            "popover",
                            "open",
                            "shadowrootclonable",
                            "shadowrootcustomelementregistry",
                            "shadowrootdelegatesfocus",
                            "shadowrootreferencetarget",
                            "shadowrootserializable",
                            "headingreset",
                            "compact",
                            "reversed",
                            "attributionsrc",
                            "autoplay",
                            "controls",
                            "loop",
                            "muted",
                            "ismap",
                            "disablepictureinpicture",
                            "disableremoteplayback",
                            "playsinline",
                            "browsingtopics",
                            "declare",
                            "async",
                            "defer",
                            "nomodule",
                            "autofocus",
                            "formnovalidate",
                            "novalidate"
                        ]
                        for logic_attribute in logic_attributes:
                            xhtml = re.sub("([ \\t\\r\\n])(" + logic_attribute + ")([ \\t\\r\\n>])", '\\1\\2="\\2"\\3', xhtml, flags=re.DOTALL)

                        xhtml_dom = etree.fromstring(xhtml.encode("utf-8"), epub_xhtml_parser)

                        # 論理属性のXML形式への置換による英文の英単語を誤置換を復元し直し
                        #
                        for logic_attribute in logic_attributes:
                            xhtml = re.sub('([ \\t\\r\\n])(' + logic_attribute + ')="' + logic_attribute + '"([ \\t\\r\\n>])', '\\1\\2\\3', xhtml, flags=re.DOTALL)

                        # text = "".join(root.itertext()) # XMLアンエスケープした文字が返されてしまいます。

                        text = xhtml

                        # XML宣言文を削除
                        text = re.sub("<\\?xml[^>]*>", "", text, flags=re.DOTALL)
                        #
                        # 宣言文を削除
                        text = re.sub("<![a-zA-Z][^>]*>", "", text, flags=re.DOTALL)
                        #
                        # コメントを削除
                        text = re.sub("<!--.+-->", "", text, flags=re.DOTALL)
                        #
                        # タグを削除
                        #
                        # 開始タグを削除
                        text = re.sub("<[a-zA-Z][^>]*>", "", text, flags=re.DOTALL)
                        # 終了タグを削除
                        text = re.sub("</[a-zA-Z][^>]*>", "", text, flags=re.DOTALL)

                        lines = text.splitlines()

                        for line in lines:

                            if re.search("'", line):
                                message_string_var.set("NG: 'がHTMLエスケープされていません。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(line)

                                return
                            elif re.search('"', line):
                                message_string_var.set('NG: "がHTMLエスケープされていません。')
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(line)
                                return
                            elif re.search("<", line):
                                message_string_var.set("NG: <がHTMLエスケープされていません。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(line)
                                return
                            elif re.search(">", line):
                                message_string_var.set("NG: >がHTMLエスケープされていません。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(line)
                                return
                            elif re.search("&[^#aqgl]|&$", line):
                                message_string_var.set("NG: &がHTMLエスケープされていません。")
                                current_epub_string_var.set(current_epub)
                                current_file_string_var.set(current_file)
                                current_line_string_var.set(line)
                                return


        message_string_var.set("Maybe OK: 電子書籍(ePub)は正しいようです。")
        current_epub_string_var.set("")
        current_file_string_var.set("")
        current_line_string_var.set("")

    except Exception as exception:
        message_string_var.set("NG: " + str(exception))
        current_epub_string_var.set(current_epub)
        current_file_string_var.set(current_file)
        current_line_string_var.set("")

check_epub_button = tkinter.Button(root, text="電子書籍(ePub)チェック", command=check_epub)
check_epub_button.place(x=10, y=80)

root.mainloop()
