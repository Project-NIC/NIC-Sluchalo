/* 64 PDM microphones at 3.072 MHz as 16-bit port words at 12.288 MHz -> 64 x int16 at 192 kHz.
   Stage 0: split the port words into one byte stream a microphone (8x8 bit transposes).
   Stage 1: FIR, 64 taps on the one-bit stream by byte tables, down by 8 to 384 kHz.
   Stage 2: FIR, 52 taps, down by 2 to 192 kHz (pass 80 kHz, stop 112 kHz).
   Measures the time each stage takes for one second of sound, on one core. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#define NM 64
static double now(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec+t.tv_nsec*1e-9;}
static inline uint64_t tr8(uint64_t x){uint64_t t;
  t=(x^(x>>7))&0x00AA00AA00AA00AAULL;x^=t^(t<<7);
  t=(x^(x>>14))&0x0000CCCC0000CCCCULL;x^=t^(t<<14);
  t=(x^(x>>28))&0x00000000F0F0F0F0ULL;x^=t^(t<<28);return x;}
int main(void){
  const size_t nw=12288000, nb=nw/32;            /* port words, blocks of 8 PDM periods */
  uint16_t *in=malloc(nw*2); uint8_t *pb=malloc(nb*NM);
  int16_t *s1=malloc((size_t)NM*nb*2), *out=malloc((size_t)NM*(nb/2)*2);
  uint32_t r=12345; for(size_t i=0;i<nw;i++){r=r*1664525u+1013904223u;in[i]=r>>16;}
  static int16_t lut[8][256]; double h[64],sum=0;
  for(int i=0;i<64;i++){double t=i-31.5,x=2*M_PI*(192000.0/3072000.0)*t;
    double w=0.42-0.5*cos(2*M_PI*(i+0.5)/64)+0.08*cos(4*M_PI*(i+0.5)/64);h[i]=sin(x)/x*w;sum+=h[i];}
  for(int b=0;b<8;b++)for(int v=0;v<256;v++){double a=0;for(int k=0;k<8;k++)a+=((v>>k)&1?1:-1)*h[b*8+k];
    lut[b][v]=(int16_t)lrint(a/sum*16000);}
  int16_t c2[52]; double s2=0,g[52];
  for(int i=0;i<52;i++){double t=i-25.5,x=M_PI*0.5*t;double w=0.54-0.46*cos(2*M_PI*(i+0.5)/52);g[i]=sin(x)/x*w;s2+=g[i];}
  for(int i=0;i<52;i++)c2[i]=(int16_t)lrint(g[i]/s2*16384);
  double t0=now();
  for(size_t k=0;k<nb;k++){const uint16_t *w=in+k*32; uint8_t *o=pb+k*NM;
    for(int p=0;p<4;p++){uint64_t lo=0,hi=0;
      for(int i=0;i<8;i++){uint16_t v=w[p+4*i];lo|=(uint64_t)(v&255)<<(8*i);hi|=(uint64_t)(v>>8)<<(8*i);}
      lo=tr8(lo);hi=tr8(hi);
      for(int j=0;j<8;j++){o[p*16+j]=lo>>(8*j);o[p*16+8+j]=hi>>(8*j);} } }
  double t1=now();
  for(size_t k=7;k<nb;k++){const uint8_t *q=pb+(k-7)*NM;
    for(int m=0;m<NM;m++){int a=0;for(int b=0;b<8;b++)a+=lut[b][q[b*NM+m]];s1[(size_t)m*nb+k]=(int16_t)a;} }
  double t2=now();
  for(int m=0;m<NM;m++){const int16_t *x=s1+(size_t)m*nb; int16_t *y=out+(size_t)m*(nb/2);
    for(size_t n=26;n+26<nb/2;n++){int32_t a=0;const int16_t *xx=x+2*n-25;
      for(int j=0;j<52;j++)a+=(int32_t)c2[j]*xx[j];y[n]=a>>14;} }
  double t3=now(); long chk=0;for(size_t i=0;i<(size_t)NM*(nb/2);i+=997)chk+=out[i];
  printf("split %.0f ms, stage1 %.0f ms, stage2 %.0f ms, all %.0f ms for 1 s of sound (check %ld)\n",
    (t1-t0)*1e3,(t2-t1)*1e3,(t3-t2)*1e3,(t3-t0)*1e3,chk);
  return 0;}
