
uniform sampler2D texture1;

uniform sampler2D textureNoise;
varying vec2 vUv;
uniform float  offset;


void main() {

  vec2 uv = vUv;
  vec2 res  =vec2(512.0,512.0);
  float i=offset* texture2D( textureNoise, uv  ).r;
  vec3 col = texture2D( texture1, uv + vec2( i, i ) / res ).rgb;
  col += texture2D( texture1, uv + vec2( i, -i ) / res ).rgb;
  col += texture2D( texture1, uv + vec2( -i, i ) / res ).rgb;
  col += texture2D( texture1, uv + vec2( -i, -i ) / res ).rgb;
  col /= 4.0;

  gl_FragColor= vec4( col, 1.0 );
}
