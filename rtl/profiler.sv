`default_nettype none
module profiler (
    input logic clk, reset, valid, start, last,
    input logic [7:0] pixel,
    output logic done, good,
    output logic [13:0] x
);
  logic finish, complete;
  logic [19:0] intensity;
  logic [25:0] moment;
  raster acquisition (.clk, .reset, .valid, .start, .last, .pixel,
                      .finish, .complete, .intensity, .moment);

  // Try one quotient bit per cycle, starting at the 32-pixel place.
  logic [33:0] remainder_q, divisor_q;
  logic [13:0] quotient_q, mask_q;
  wire take_bit = remainder_q >= divisor_q;
  wire [13:0] quotient_next = take_bit ? quotient_q | mask_q : quotient_q;

  always_ff @(posedge clk) begin
    if (reset) begin
      done <= 0;
      good <= 0;
      x <= 0;
      mask_q <= 0;
      quotient_q <= 0;
      remainder_q <= 0;
      divisor_q <= 0;
    end else begin
      done <= 0;
      good <= 0;
      if (|mask_q) begin
        quotient_q <= quotient_next;
        if (take_bit) remainder_q <= remainder_q - divisor_q;
        divisor_q <= divisor_q >> 1;
        mask_q <= mask_q >> 1;
        if (mask_q[0]) begin
          done <= 1;
          good <= 1;
          x <= quotient_next;
        end
      end
      if (finish && complete && |intensity) begin
        remainder_q <= {moment, 8'd0};
        divisor_q <= {1'b0, intensity, 13'd0};
        quotient_q <= 0;
        mask_q <= 14'h2000;
      end else if (finish && !(|mask_q)) begin
        done <= 1;
        x <= 0;
      end
    end
  end
endmodule
`default_nettype wire
