uniform float bloom;
uniform sampler2D texture1;
varying vec2 vUv;


void main() {

  vec2 uv = vUv;
  vec3 color =  texture2D(texture1, uv).rgb;
  gl_FragColor = vec4( color  *bloom, 1.0 );
}
