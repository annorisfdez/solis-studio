
varying vec2 vUv;

uniform vec3 color1 ;
uniform vec3 color2 ;
void main() {

  vec2 uv = vUv;
  vec3 colorLeft=color1;
  vec3 colorRight=color2;

  float floor =1.0- (pow(1.0-uv.y,16.0)/6.0);
  gl_FragColor = vec4( mix( colorLeft , colorRight ,uv.x )*floor, 1.0 );

}
