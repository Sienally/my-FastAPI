from fastapi import APIRouter, UploadFile, HTTPException, File, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import List
import os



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
                height: 1000px;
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
            <a href="/database/jdk/OpenJDK8U-jdk_x64_windows_hotspot.zip">绿色解压即用JAVA开发工具包-JDK8.zip</a>
            <a href="/database/jdk/OpenJDK11U-jdk_x64_windows_hotspot.zip">绿色解压即用JAVA开发工具包-JDK11.zip</a>
            <a href="/database/jdk/OpenJDK17U-jdk_x64_windows_hotspot.zip">绿色解压即用JAVA开发工具包-JDK17.zip</a>
            <a href="/database/jdk/OpenJDK21U-jdk_x64_windows_hotspot.zip">绿色解压即用JAVA开发工具包-JDK21.zip</a>
            <a href="/database/mingw64/mingw64.zip">C/C++的gcc编译器工具包-mingw64.zip</a>
            <a href="/database/node-js/node-v24.19.0-x64.msi">JS本地运行内核-Node.js安装程序</a>
            <a href="/database/sqlite3/sqlite-tools-win-x64-3500400.zip">超轻量级数据库-SQLite3.zip</a>
            <a href="/database/CentOS/CentOS-7-x86_64-DVD-1810.iso">经典Linux系统镜像-CentOS.iso</a>
            <a href="/database/finalshell/finalshell_windows_x64.exe">绿色好用的ssh连接工具-finalshell.exe</a>
            <a href="/database/MobaXterm/MobaXterm_Portable_v21.3.zip">ssh连接工具MobaXterm</a>
            <a href="/database/Git/Git-2.56.1.2-64-bit.exe">本地版本控制工具-Git.exe</a>
            <a href="/database/PCL可用版本/Plain Craft Launcher 2.exe">我的世界PCL2启动器可用版本</a>
            <a href="/database/WLAN/main.exe">局域网互传文件-自用程序</a>
            <a href="/database/jm/base.apk" id="JM">JMComic3</a>
            <a href="/database/xxt/base.apk" id="xxt">暴力破解学习通签到问题</a>
            <a href="/database/omofun/omofun-2.0.1-setup.exe" id="omofun">看番无忧-omofun-PC端</a>
            <a href="/database/omofun/omofun-mobile.apk" id="omofun-mobile">看番无忧-omofun-手机端</a>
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
    
    
    
# 啥也没有
@router.get("/download/notfound")
async def get_file_notfound():
    raise HTTPException(status_code=404, detail="啥也没有喵")
    
    
    
    

    
# 上传任何东西
save_dir = ("/home/public/Web/Project1/database/upload")
if not os.path.exists(save_dir):
    os.mkdir(save_dir)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    if "/" in file.filename or "\\" in file.filename:
        raise HTTPException(status_code=500, detail="上传文件不允许包含'/'符号")

    save_path = os.path.join(save_dir, file.filename)
    with open(save_path, "wb")as f:
        while True:
            chunk = await file.read(1024*1024*1024)  # 1G的读取速度
            if not chunk:
                break
            f.write(chunk)
        
    return {"info": "上传成功！"}