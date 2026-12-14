// 处理URL
function dealUrl(){
    // 获取参数kw
    const url = new URL(location.href);
    let kw = url.searchParams.get("kw");
    if (kw){
        let relkw = decodeURIComponent(kw);
        // 更改当前页面title值
        document.title = relkw;
        
        const labelSearch = document.getElementById("label-search");
        const searchTtile = document.getElementById("search-title");
        labelSearch.innerHTML = `搜索"${relkw}"`;
        searchTtile.innerHTML = `搜索“${relkw}”`;
        return relkw;
    }
    else {
        const body = document.body;
        body.style.marginTop="50px";
        body.style.display="flex";
        body.style.justifyContent="center";
        body.innerHTML="请确保链接参数正确并重新访问";
        body.style.fontSize="30px";
    }
}




// 抓取数据并处理
async function getData(kw) {
    // get请求方法
    const relkw = encodeURIComponent(kw);
    const res = await fetch(`/api/products/search?kw=${relkw}`);
    if (!res.ok) {
        // 失败请求
        alert("请求失败，请检查网络");
        return -1;
    }
    else {
        // 成功请求
        const result = await res.json();
        // alert(JSON.stringify(result));

        if (result.total === 0) {
            // 没有数据
            // 改查找量为0
            const count = document.querySelector("#search-result > p > span");
            count.innerHTML = 0;
            return 0;
        }
        else {
            // 有数据
            // 展示逻辑
            for (let i=1; i <= result.currentTotal; i++) {
                let product = document.getElementById(`product${i}`);
                product.style.display="flex";
            }
            
            // 改查找量
            const count = document.querySelector("#search-result > p > span");
            count.innerHTML = result.total;

            // 提取列表数据
            const dataList = result.products;
            let i = 1;
            for (let productInfo of dataList) {
                let product = document.getElementById(`product${i}`);
                product.querySelector("img").src = productInfo.image;
                product.querySelector(".detail-info > h2").textContent = productInfo.title;
                product.querySelector(".detail-info > .description > p").textContent = productInfo.description + productInfo.content;
                product.querySelector(".detail-info > .author").textContent = productInfo.author;
                product.querySelector(".detail-info > .views > span").textContent = productInfo.views;
                i++;
                // alert(JSON.stringify(productInfo));
            }
            
            return 1;
        }
    }
}




// 左侧分类点击事件
function categoryLabel(){
    const allType = document.getElementById("all-type");
    const baseModel = document.getElementById("base-model");
    const deliverable = document.getElementById("deliverable");
    allType.onclick = async function() {
        selfLine = document.querySelector("#all-type > .line");
        selfLine.style.display="block";
        otherLine1 = document.querySelector("#base-model > .line");
        otherLine1.style.display="none";
        otherLine2 = document.querySelector("#deliverable > .line");
        otherLine2.style.display="none";
    }
    baseModel.onclick = async function() {
        selfLine = document.querySelector("#base-model > .line");
        selfLine.style.display="block";
        otherLine1 = document.querySelector("#all-type > .line");
        otherLine1.style.display="none";
        otherLine2 = document.querySelector("#deliverable > .line");
        otherLine2.style.display="none";
    }
    deliverable.onclick = async function() {
        selfLine = document.querySelector("#deliverable > .line");
        selfLine.style.display="block";
        otherLine1 = document.querySelector("#all-type > .line");
        otherLine1.style.display="none";
        otherLine2 = document.querySelector("#base-model > .line");
        otherLine2.style.display="none";
    }
}




// 主函数
async function main() {

    // 处理URL
    const kw = dealUrl();

    // 抓数据
    await getData(kw);


    // 点击搜索结果
    const labelSearch = document.getElementById("label-search");
    labelSearch.onclick = function() {
        // 刷新界面
        location.reload();
    }


    // 绑定监听左侧分类标签
    categoryLabel();

}





window.onload = async () => {
    await main();
}