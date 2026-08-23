/**
 * ===========================================================
 * 🐸 HTTP Request用 Form generator 🐍
 * ===========================================================
 */

/**
 * 汎用的なHTTP Request用のform Generator
 *
 * @param {string} domain ドメイン
 * @param {string} path パス
 * @param {string} method メソッド
 * @param {Object} data Form Data {name: value}
 *
 * @returns {element} forrm
 */
export const generateForm = ({ path = "/", method = "POST", data = {} }) => {
  // form を動的に作成
  const form = document.createElement("form");

  form.method = method;
  form.action = path; // 現在のオリジンからの相対パスで遷移(環境ごとのドメイン差異を気にしなくて済む)
  form.style.display = "none"; // 画面に見せないようにする

  Object.keys(data).forEach((name) => {
    const input = document.createElement("input");
    input.type = "hidden";
    input.name = name;
    input.value = data[name];
    form.appendChild(input);
  });

  // フォームを `document` に追加して `submit`
  document.body.appendChild(form);
  return form;
};
