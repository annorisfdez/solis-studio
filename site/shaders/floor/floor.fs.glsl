
varying vec2 vUv;
uniform float alpha;

void main() {
vec2 uv = vUv-vec2(0.5);
  float l =1.0-length(uv)*2.0 ;
  float alpha = smoothstep(0.0,0.5,l)*alpha;
gl_FragColor = vec4(1.0,1.0,1.0,alpha ) ;
}
