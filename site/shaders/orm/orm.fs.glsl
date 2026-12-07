
varying vec2 vUv;
uniform sampler2D texture1;
uniform sampler2D texture2;
uniform float alpha;
void main() {

  vec2 uv = vUv;
uv.y =1.0-uv.y;
  gl_FragColor = texture2D( texture2, uv  );
  gl_FragColor.r =mix(1.0, texture2D( texture1, uv  ).r,alpha);
}
