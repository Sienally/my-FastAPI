from fastapi import APIRouter, UploadFile, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import List



router = APIRouter(prefix="/api/files", tags=["文件下载"])

router.mount("/database", StaticFiles(directory="/home/public/Web/Project1/database"), name="database")



# 首页
@router.get("/download")
async def get_page():
    return HTMLResponse("""
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>资源镜像中心</title>
            <link rel="icon" type="image/png" href="/static/img/ciallo.png">
        </head>
        <style>
            * {
                padding: 0;
                margin: 0;
                box-sizing: border-box;
            }
            h1 {
                margin-top: 30px;
                text-align: center;
                font-size: 40px;
            }
            #box {
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                gap: 30px;
                width: 500px;
                height: 800px;
                background: lightyellow;
                margin: 30px auto;
                border-radius: 40px;
            }
            #box > #JM {
                /* 禁漫默认不显示 */
                display: none;
            }
            #box > #xxt {
                /* 随地大小签默认不显示 */
                display: none;
            }
            #box > #omofun-mobile {
                /* omofun手机端默认不显示 */
                display: none;
            }
            #box > .notfound {
                /* 默认不显示 */
                display: none;
            }
            a {
                font-size: 20px;
            }
            
            @media (max-width: 450px) {
                h1 {
                    margin-top: 30px;
                    font-size: 35px;
                }
                a {
                    font-size: 18px;
                }
                #box {
                    width: 85%;
                    height: 800px;
                    gap: 25px;
                    border-radius: 60px;
                }
                #box > #JM {
                    /* 手机端禁漫暂不显示 */
                    display: none;
                }
                #box > #xxt {
                    /* 手机端随地大小签显示 */
                    display: block;
                }
                #box > #omofun {
                    /* 电脑端omofun不显示 */
                    display: none;
                }
                #box > #omofun-mobile {
                    /* 手机端omofun显示 */
                    display: block;
                }
                #box > .notfound {
                    /* 手机端暂不显示 */
                    display: none;
                }
            }
        </style>
        
        <h1>下载首页</h1>
        <div id="box">
            <a href="/api/files/download/Kettle">Kettle(已兼容MySQL驱动)</a>
            <a href="/api/files/download/JDK8">绿色解压即用JAVA开发工具包-JDK8.zip</a>
            <a href="/api/files/download/JDK11">绿色解压即用JAVA开发工具包-JDK11.zip</a>
            <a href="/api/files/download/JDK17">绿色解压即用JAVA开发工具包-JDK17.zip</a>
            <a href="/api/files/download/JDK21">绿色解压即用JAVA开发工具包-JDK21.zip</a>
            <a href="/api/files/download/mingw64">C/C++的gcc编译器工具包-mingw64.zip</a>
            <a href="/api/files/download/node.js">JS本地运行内核-Node.js安装程序</a>
            <a href="/api/files/download/sqlite3">超轻量级数据库-SQLite3.zip</a>
            <a href="/api/files/download/CentOS">经典Linux系统镜像-CentOS.iso</a>
            <a href="/api/files/download/finalshell">绿色好用的ssh连接工具-finalshell.exe</a>
            <a href="/api/files/download/Git">本地版本控制工具-Git.exe</a>
            <a href="/api/files/download/PCL2">我的世界PCL2启动器可用版本</a>
            <a href="/api/files/download/jm" id="JM">JMComic3</a>
            <a href="/api/files/download/xxt" id="xxt">暴力破解学习通签到问题</a>
            <a href="/api/files/download/omofun" id="omofun">看番无忧-omofun-PC端</a>
            <a href="/api/files/download/omofun-mobile" id="omofun-mobile">omofun-手机端</a>
            <a href="/api/files/download/notfound" class="notfound">王源的看p神器</a>
            <a href="https://www.linuxprobe.com/chapter-00.html" target="_blank">学习Linux最全面网站</a>
        </div>
    """, status_code=200, media_type="text/html")





# Kettle
@router.get("/download/Kettle")
async def get_file_Kettle():
    return FileResponse(
        path = "./database/Kettle/Kettle-for-Windows.rar",  # 文件存放的真实地址
        filename = "Kettle-for-Windows.rar",      # 浏览器弹出下载框时显示的文件名
        media_type = "application/rar",           # 内容类型, 不写会自动猜测
        content_disposition_type = "attachment"
        # attachment=下载弹窗;  inline=浏览器直接打开(图片/pdf预览)
    )
    
      
      
      
# sqlite3
@router.get("/download/sqlite3")
async def get_file_sqlite3():
    return FileResponse(
        path = "./database/sqlite3/sqlite-tools-win-x64-3500400.zip",  
        filename = "sqlite3-tools-x64-for-Windows.zip",     
        media_type = "application/zip", 
        content_disposition_type = "attachment"
    )
    
    
    
# node.js
@router.get("/download/node.js")
async def get_file_nodeJs():
    return FileResponse(
        path = "./database/node-js/node-v24.19.0-x64.msi",  
        filename = "Node.js-x64-for-Windows.msi",    
        media_type = "application/x-msi",  
        content_disposition_type = "attachment"
    )
    
    
    
# JDK 8, 11, 17, 21
@router.get("/download/JDK{version}")
async def get_file_JDK(version: int):
    return FileResponse(
        path = f"./database/jdk/OpenJDK{version}U-jdk_x64_windows_hotspot.zip",  
        filename = f"JDK{version}-x64-for-Windows.zip", 
        media_type = "application/zip",     
        content_disposition_type = "attachment"
    )
    
    
    
# jm
@router.get("/download/jm")
async def get_file_jm():
    return FileResponse(
        path = "./database/jm/base.apk.1",  
        filename = "base.apk",      
        media_type = "application/apk",
        content_disposition_type = "attachment"
    )
    
    
    
# omofun-PC
@router.get("/download/omofun")
async def get_file_omofun_PC():
    return FileResponse(
        path = "./database/omofun/omofun-2.0.1-setup.exe",  
        filename = "omofun-Windows.exe",   
        media_type = "application/x-msdownload",   
        content_disposition_type = "attachment"
    )

# omofun-mobile
@router.get("/download/omofun-mobile")
async def get_file_omofun_mobile():
    return FileResponse(
        path = "./database/omofun/omofun-mobile.apk",  
        filename = "omofun-moblie.apk",   
        media_type = "application/apk",   
        content_disposition_type = "attachment"
    )
    
    
    
    
    

# mingw64
@router.get("/download/mingw64")
async def get_file_mingw64():
    return FileResponse(
        path = "./database/mingw64/mingw64.zip",  
        filename = "mingw64-Windows.zip",    
        media_type = "application/zip",  
        content_disposition_type = "attachment"
    )
    
    
    
# CentOS
@router.get("/download/CentOS")
async def get_file_CentOS():
    return FileResponse(
        path = "./database/CentOS/CentOS-7-x86_64-DVD-1810.iso",  
        filename = "CentOS-7-x86_64-DVD-1810.iso", 
        media_type = "application/octet-stream",     
        content_disposition_type = "attachment"
    )
    
    


# finalshell 
@router.get("/download/finalshell")
async def get_file_finalshell():
    return FileResponse(
        path = "./database/finalshell/finalshell_windows_x64.exe",  
        filename = "finalshell for Windows.exe", 
        media_type = "application/x-msdownload",     
        content_disposition_type = "attachment"
    )
    
    



# Git
@router.get("/download/Git")
async def get_file_Git():
    return FileResponse(
        path = "./database/Git/Git-2.56.1.2-64-bit.exe",  
        filename = "Git-Windows.exe", 
        media_type = "application/x-msdownload",     
        content_disposition_type = "attachment"
    )



    

# PCL2可用版本
@router.get("/download/PCL2")
async def get_file_PCL2():
    return FileResponse(
        path = "./database/PCL可用版本/Plain Craft Launcher 2.exe",  
        filename = "PCL2.exe",      
        media_type = "application/x-msdownload",
        content_disposition_type = "attachment"
    )  
    
    
    
    
# 随地大小签
@router.get("/download/xxt")
async def get_file_xxt():
    return FileResponse(
        path = "./database/xxt/base.apk",  
        filename = "随地大小签.apk",      
        media_type = "application/apk",
        content_disposition_type = "attachment"
    )  
    
    
    
    
# 啥也没有
@router.get("/download/notfound")
async def get_file_notfound():
    raise HTTPException(status_code=404, detail="啥也没有喵")
    
    
    
    
    
    
    
    
    
    
    
# 上传任何东西
@router.post("/uploads")
async def upload_files(files: List[UploadFile]):
    for f in files:
        with open(f"./database/any/{f.filename}", "wb")as fp:
            fp.write(await f.read())
    return {
        "code": 200,
        "count": len(files)
    }