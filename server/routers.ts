import { COOKIE_NAME } from "@shared/const";
import { getSessionCookieOptions } from "./_core/cookies";
import { systemRouter } from "./_core/systemRouter";
import { publicProcedure, router, protectedProcedure } from "./_core/trpc";
import { z } from "zod";
import { getCategories, getProducts, getProductById, getProductsByCategory, getCartItems, addToCart, updateCartItem, removeFromCart, clearCart, createOrder, getOrdersByUser, getOrderById, getReviewsByProduct, addReview } from "./db";

export const appRouter = router({
  system: systemRouter,
  auth: router({
    me: publicProcedure.query(opts => opts.ctx.user),
    logout: publicProcedure.mutation(({ ctx }) => {
      const cookieOptions = getSessionCookieOptions(ctx.req);
      ctx.res.clearCookie(COOKIE_NAME, { ...cookieOptions, maxAge: -1 });
      return {
        success: true,
      } as const;
    }),
  }),

  products: router({
    list: publicProcedure
      .input(z.object({ limit: z.number().default(20), offset: z.number().default(0) }).optional())
      .query(async ({ input }) => {
        return getProducts(input?.limit || 20, input?.offset || 0);
      }),
    categories: publicProcedure.query(async () => {
      return getCategories();
    }),
    byId: publicProcedure
      .input(z.object({ id: z.number() }))
      .query(async ({ input }) => {
        return getProductById(input.id);
      }),
    byCategory: publicProcedure
      .input(z.object({ categoryId: z.number() }))
      .query(async ({ input }) => {
        return getProductsByCategory(input.categoryId);
      }),
  }),

  cart: router({
    list: protectedProcedure.query(async ({ ctx }) => {
      return getCartItems(ctx.user.id);
    }),
    add: protectedProcedure
      .input(z.object({ productId: z.number(), quantity: z.number().default(1) }))
      .mutation(async ({ ctx, input }) => {
        return addToCart(ctx.user.id, input.productId, input.quantity);
      }),
    update: protectedProcedure
      .input(z.object({ id: z.number(), quantity: z.number() }))
      .mutation(async ({ input }) => {
        return updateCartItem(input.id, input.quantity);
      }),
    remove: protectedProcedure
      .input(z.object({ id: z.number() }))
      .mutation(async ({ input }) => {
        return removeFromCart(input.id);
      }),
    clear: protectedProcedure.mutation(async ({ ctx }) => {
      return clearCart(ctx.user.id);
    }),
  }),

  orders: router({
    list: protectedProcedure.query(async ({ ctx }) => {
      return getOrdersByUser(ctx.user.id);
    }),
    byId: protectedProcedure
      .input(z.object({ id: z.number() }))
      .query(async ({ input }) => {
        return getOrderById(input.id);
      }),
    create: protectedProcedure
      .input(z.object({ totalPrice: z.number(), shippingAddress: z.string() }))
      .mutation(async ({ ctx, input }) => {
        return createOrder(ctx.user.id, input.totalPrice, input.shippingAddress);
      }),
  }),

  reviews: router({
    byProduct: publicProcedure
      .input(z.object({ productId: z.number() }))
      .query(async ({ input }) => {
        return getReviewsByProduct(input.productId);
      }),
    add: protectedProcedure
      .input(z.object({ productId: z.number(), rating: z.number().min(1).max(5), comment: z.string() }))
      .mutation(async ({ ctx, input }) => {
        return addReview(input.productId, ctx.user.id, input.rating, input.comment);
      }),
  }),
});

export type AppRouter = typeof appRouter;
